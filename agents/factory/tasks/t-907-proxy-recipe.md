# `make ci` on a worker machine of the cloud (behind its proxy)

Written by the builder of t-907, run from start to end by auditor 1 of t-907 (2027-01-01). Status: PROVEN.

Start `dockerd` as root from a shell that has `HTTPS_PROXY`. Put both files in one folder and run `bash prepare.sh <branch>` as root. Then: `cd /srv/ci/clone && /srv/ci/as-1001.sh make ci`.

I ran the parts of `prepare.sh`, but not the final file from start to end. `/srv/ci/clone` must not exist before.

`relay.py`:

```python
import asyncio, sys

async def copy(reader, writer):
    try:
        while data := await reader.read(65536):
            writer.write(data)
            await writer.drain()
    except OSError:
        pass
    finally:
        writer.close()

async def connect(reader, writer):
    try:
        proxy_reader, proxy_writer = await asyncio.open_connection("127.0.0.1", int(sys.argv[1]))
    except OSError:
        writer.close()
        return
    await asyncio.gather(copy(reader, proxy_writer), copy(proxy_reader, writer))

async def main():
    server = await asyncio.start_server(connect, "172.17.0.1", 3128)
    await server.serve_forever()

asyncio.run(main())
```

`prepare.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
base=/srv/ci
# The public certificates and the one of the proxy: the proxy does not open every connection.
certificates=/root/.ccr/ca-bundle.crt
mkdir -p "$base/home/.docker"

# 1. The relay: containers cannot reach a proxy on 127.0.0.1.
setsid python3 "$here/relay.py" "${HTTPS_PROXY##*:}" > "$base/relay.log" 2>&1 < /dev/null &

# 2. DOCKER_CONFIG: docker gives this proxy to every build and container.
cat > "$base/home/.docker/config.json" <<'JSON'
{"proxies": {"default": {
  "httpsProxy": "http://172.17.0.1:3128",
  "noProxy": "localhost,127.0.0.1,::1,mysql-test"
}}}
JSON

# 3. git of user 1001 must know the certificate. ci.sh takes GIT_SSL_CAINFO away.
cp "$certificates" "$base/proxy-ca.crt"
printf '[http]\n\tsslCAInfo = %s\n' "$base/proxy-ca.crt" > "$base/home/.gitconfig"
chown -R 1001:1001 "$base"
chmod 755 "$base"

cat > "$base/as-1001.sh" <<'SH'
#!/usr/bin/env bash
exec setpriv --reuid 1001 --regid 1001 --groups "$(stat -c %g /var/run/docker.sock)" \
    env -i PATH="$PATH" HOME=/srv/ci/home DOCKER_CONFIG=/srv/ci/home/.docker \
    HTTPS_PROXY="$HTTPS_PROXY" https_proxy="$HTTPS_PROXY" \
    CI_DOCKERFILE=/srv/ci/proxy.Dockerfile "$@"
SH
chmod 755 "$base/as-1001.sh"

# 4. A fresh clone.
"$base/as-1001.sh" git clone --quiet --branch "$1" \
    https://github.com/mizuthethird-arch/barpraza-server "$base/clone"

# 5. The changed Dockerfile. A heredoc, because docker/.dockerignore is `*`.
committed=$base/clone/docker/workspace.Dockerfile
{
    sed '/^FROM /q' "$committed"
    echo "COPY <<'EOF' /usr/local/share/proxy-bundle.crt"
    cat "$certificates"
    echo EOF
    cat <<'DOCKER'
ENV SSL_CERT_FILE=/usr/local/share/proxy-bundle.crt CARGO_HTTP_CAINFO=/usr/local/share/proxy-bundle.crt
RUN sed -i 's/http:/https:/' /etc/apt/sources.list.d/debian.sources \
    && echo 'Acquire::https::CAInfo "/usr/local/share/proxy-bundle.crt";' > /etc/apt/apt.conf.d/99proxy
DOCKER
    # cargo audit reads only the certificates of the system, so they are replaced before USER.
    sed -e '1,/^FROM /d' -e '/^USER /i RUN cp /usr/local/share/proxy-bundle.crt /etc/ssl/certs/ca-certificates.crt' "$committed"
} > "$base/proxy.Dockerfile"
chmod 644 "$base/proxy.Dockerfile"
```

## Notes of the auditor who ran it as it is written (2027-01-01, PROVEN)

- Before it: `setsid dockerd > <log> 2>&1 < /dev/null &` and wait until `docker version` answers.
- After it: the relay and dockerd go on until the machine is gone.
- A second clone: `/srv/ci/as-1001.sh git clone …` into a folder that belongs to 1001, then `/srv/ci/as-1001.sh make ci` there. Only one run at a time.
- `prepare.sh` ends with 0 even when the relay has failed. `proxy.Dockerfile` is made once: a branch with another `workspace.Dockerfile` needs a new one.
- One run takes about 5.5 minutes with an empty machine.
