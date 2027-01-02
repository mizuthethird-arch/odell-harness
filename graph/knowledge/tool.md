# Knowledge: tools

## K-tool-001 — GitHub's own merge writes the account's email into the commit
- Status: PROVEN
- Verified: 2026-12-31 · Source: `git log` of the first pull request merged in barpraza-server
- Detail: the merge button and the merge API use the address of the account unless "Keep my email addresses private" is on. Until 2027-01-02 the merge commit was therefore made locally with the noreply address. Now the setting is on and GitHub merges, with a check of its trial merge before (D-022).
- Detail 2 (2027-01-02): all commits from the cloud are signed with one key of the cloud service, which is on no account: GitHub says `unknown_key`, Unverified. A commit that GitHub makes itself is Verified. So with the private address on, a merge by GitHub gives verified commits. The cloud key does not belong on the Owner's account.

## K-tool-002 — A coverage image fails behind a proxy with UnknownIssuer
- Status: REPORTED-ONLY
- Verified: 2026-12-31 · Source: reports of the T003 builder and auditor
- Detail: rustup inside the image build does not know the certificate of the proxy. A copy of the Dockerfile outside the repository with the CA bundle added builds; the Dockerfile in the repository stays unchanged. Start `dockerd` first. The proxy also refuses plain http with 405: in the copy, change `http:` to `https:` in `/etc/apt/sources.list.d/debian.sources` before `apt-get update` (PROVEN 2027-01-01, auditor 1 of t-911). The copy also needs `SSL_CERT_FILE` and `CARGO_HTTP_CAINFO` as ENV, and apt needs `Acquire::https::CAInfo`; with these all 15 steps were green (PROVEN 2027-01-01, auditor 1 of t-913). Since T029 `docker/.dockerignore` is `*`, so COPY cannot bring in the certificate; a heredoc `COPY <<'EOF'` in the copy of the Dockerfile works (PROVEN 2027-01-01, auditor of t-916). Give the whole bundle `/root/.ccr/ca-bundle.crt`, not only the certificate of the proxy, or apt finds no package. The whole recipe: agents/factory/tasks/t-907-proxy-recipe.md.

## K-tool-003 — A worker session cannot send its report to the Coordinator
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker 1 of t-911; the same refusal hit the Coordinator when writing to a worker
- Detail: send_message was refused ("cannot tell which conversation this session belongs to"), so nothing wakes the Coordinator. The report stays the last message of the worker's session. The Coordinator sets a timer of a few minutes with every start, looks at the state of the session and reads the report there. Read at least 40 entries: when somebody has the session open, entries of the viewer push the report off a short page (two and a half minutes lost in t-913).

## K-tool-004 — Any call of cargo in a checkout with rust-toolchain.toml lets rustup download that toolchain
- Status: PROVEN
- Verified: 2027-01-01 · Source: three workers of t-911; also with `--offline` and `--version`
- Detail: set `RUSTUP_AUTO_INSTALL=0` where nothing may be installed. Export it for the whole shell: `rustup toolchain list` downloads too (auditor of t-916). Where the pinned toolchain is missing, `RUSTUP_TOOLCHAIN=stable` built and tested the repository (security check of t-916).

## K-tool-005 — The cloud environment adds a credit line to every text of a pull request that is sent from it
- Status: PROVEN
- Verified: 2027-01-01 · Source: pull request 350, saved twice without the line and read back
- Detail: no setting for it is documented. GitHub also shows the app through which it was sent. Only an edit of the Owner in the browser keeps the line away (pull request 346). Agents write no such line themselves, and nobody saves the text again after the Owner has edited it. The official setting `attribution` in `.claude/settings.json` turns off only what the tool itself writes (commit trailer, session link, its own text in a pull request); the line of the cloud still came on pull request 352, opened from a session that had read the setting. A pull request that is opened outside the cloud does not pass through it.

## K-tool-006 — A mount over a missing folder inside the mounted repository leaves a folder of root on the host
- Status: PROVEN
- Verified: 2027-01-01 · Source: researcher of t-916, compose 5.8.1
- Detail: a committed `.gitkeep` prevents it. `docker compose run --volume` replaces a tmpfs in the long form under `volumes`, and ends in "Duplicate mount point" with the short key `tmpfs:`.

## K-tool-007 — `mysqladmin ping` ends with 0 even with a wrong password
- Status: PROVEN
- Verified: 2027-01-01 · Source: researcher of t-916: healthy container, 0 of 41 logins
- Detail: a health check that proves the login is `mysql -h 127.0.0.1 -uroot -e "select 1"`.

## K-tool-008 — A volume of cargo that one user number filled is closed to another number
- Status: PROVEN
- Verified: 2027-01-01 · Source: researcher of t-916, `make lint` as 1001 after 1000
- Detail: every container that uses the volume cargo-registry runs with the same number.

## K-tool-009 — make turns every failing script into the exit code 2
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker of the plan of t-916
- Detail: a sheet says whose number it means. A test through make that waits for 1 is red forever.

## K-tool-010 — `git add -A` leaves out a file in an ignored folder without a word
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker of the plan of t-916, secrets/.gitkeep
- Detail: use `git add -f`, and let a test ask `git ls-files`. A tmpfs over the folder hides the file in the container too, so a test never asks the disk.

## K-tool-011 — A `for` loop in `sh -c` returns only the result of its last round
- Status: PROVEN
- Verified: 2027-01-01 · Source: auditor 1 of t-916, a bucket that could not be made stayed hidden
- Detail: write `set -e` before the loop. `weed shell` 4.59 ends with 1 when it refuses a bucket name, so `set -e` stops there; a name with a blank makes a bucket of its first word and ends with 0.

## K-tool-012 — With `GIT_DIR` set, `git -C <copy>` works on the other repository
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker of the plan of t-907, run with git, bash and make
- Detail: Git sets it in hooks. A checkout in the copy changed the repository of the caller. Unset every `GIT_*` before the first git command. In a linked worktree the hook of the harness set `core.bare = true` in the shared config this way (t-920).

## K-tool-013 — Hooks of the caller run in every clone
- Status: PROVEN
- Verified: 2027-01-01 · Source: auditor 1 of t-907, run with real git
- Detail: A hook that ends with 0 can change the merge, and one that fails gives `git merge` the exit code 1, the same as a conflict. Clone with `--config core.hooksPath=/dev/null`. `git merge --no-verify` is not enough: `prepare-commit-msg` and `post-merge` still run. The setting also stops hooks that `init.templateDir` copies in.

## K-tool-014 — `mktemp -d` gives a relative path when TMPDIR is relative
- Status: PROVEN
- Verified: 2027-01-01 · Source: auditor 1 of t-907, run with real git
- Detail: After a `cd` the clean-up misses the folder. Make the path absolute first.

## K-tool-015 — A variable of an image reaches every command; `env` takes it away for one
- Status: PROVEN
- Verified: 2027-01-02 · Source: t-928, T037: RUST_TEST_THREADS of the workspace image
- Detail: `-u NAME`, `-uNAME`, `--unset NAME` and `--unset=NAME` all work. Proof from the host: `/proc/<pid>/environ` of a process in the container.
