# t-916 — repairs of the tests, found by the attacker before the build

Work list of test writer 3. Base: 5b1e1ec. Each planted fault below leaves both test files green today and must turn a test red. The simple solution of the sheet passes all tests of today and must go on passing.

## In app/tests/platform_compose.rs

- **R1, health of mysql.** Green today with `|| true`, `; true`, a single `$`, CMD without a shell, `echo mysql …`, `-uops`, `disable: true`. Compare the whole `test` with the text of S8 in the form `["CMD-SHELL", "<text>"]` and refuse `disable`. The other ways to write it, which the test of today allows, go away: one right text is simpler.
- **R2, mounts and secrets of every service.** Green today with the repository or `./secrets` mounted into lgtm, a second mount of the repository, `./secrets` below another target, docker.sock in caddy, `mysql_root_password` for lgtm, `mfa_secret_key` for mailpit. One table with each service: its full list of mounts from the host, and its full list of secrets. Volumes by name (mysql-data, cargo-registry …) stand in the same table.
- **R3, other health checks.** Green today with `["CMD", "true"]`, `["NONE"]`, `|| true` in caddy, seaweedfs, mailpit, lgtm. Refuse `NONE`, `disable`, a check that is only `true`, and `|| true` or `; true` at the end.
- **R4, secrets as values.** Green today with `S3_SECRET_KEY: abcdef` in compose.yaml and `MFA_SECRET_KEY=abcdef` in env/dev.env.example. A name that ends with PASSWORD, SECRET, KEY, KEYS, TOKEN, PEPPER or SALT has no value in either file; only `…_FILE` with a path below /run/secrets is allowed. GOOGLE_CLIENT_SECRET stays a comment.
- **R5, wiring.** One test compares every path of env/dev.env.example with the targets of the secrets of `server`, in both directions. One names the target of the SQL file, mysql-data at /var/lib/mysql, and the four buckets bp-media, bp-photos, bp-exports, bp-invoices.

## In app/tests/platform_secrets.rs

- **R6, what the scripts do to files.** The stand-in sees only calls. Green today when a script deletes or opens the secrets, or prints one. Plant secrets and the SQL file, run `make secrets`, `make up only=infra` and `make down`, then compare content, modes and the list of files with before, and search the output for the planted values.
- **R7, down fails.** `docker … down || true` is green today. Add `down` to the table of `make_secrets_and_make_up_stop_at_the_first_call_that_fails`; give the test a name that fits.
- **R8, output and files of a good run.** Green today when the program prints the private part `d` alone, or writes a copy of a password to env/backup.txt. Use `shows_a_secret` on the good run too, and compare the full list of written files.
- **R9, the private part fits.** New line in S9: in each signing key, `d` fits `x` and `y`. Rows: `d` missing, empty, of another pair; a foreign `y` in the public keys.
- **R10, mode of the SQL file.** It is 0644: the user of the mysql container reads it, and the folder is 0700.
- **R11, scripts.** up.sh itself ends with 1 (started once directly, not through make). The stand-in prints a line to stderr when it fails, and this line is in the output of make. secrets.sh, up.sh and down.sh set no `COMPOSE_FILE`: the stand-in records the variables whose names start with `COMPOSE_`, and there is none.
- **R12, the user otel_monitor.** Its three statements are compared with the ones of today: PROCESS and REPLICATION CLIENT on everything, SELECT on performance_schema, nothing else.
- **R13, the machine.** GNUMAKEFLAGS and MFLAGS of the machine turn five tests red today. The tests start make without them, as they do with MAKEFLAGS.
