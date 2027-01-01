# t-916 — repairs after the audit, before the merge

Base: d2004d2. Two auditors looked at it. The whole CI in Docker was green but for the step Coverage; the real start works. First the test writer (T), then the builder (B).

## For the test writer

- **T1, coverage.** `run_program` in platform_secrets.rs clears LLVM_PROFILE_FILE, so the measured program writes a profile into the folder that the test lists, and `make coverage m=app` is red. Pass this one variable on (K-test-026). Proof: `cargo llvm-cov --locked -p app --fail-under-lines 75` is green, or the reason why it cannot run on this machine.
- **T2, one wrong coordinate.** A signing key with the right `d` and a wrong `y`, then with a wrong `x`, each with public keys that agree with it: an error. Today a check of `x` alone stays green.
- **T3, VAPID.** A private key that is no key, with the public file missing: an error, and no public file is written.
- **T4, names and paths.** In env/dev.env.example each `X_FILE` has the path /run/secrets/x in small letters; the one exception is SEED_PRINT_TOKEN_FILE with print_token_kitchen. This takes the place of the comparison of the two sets, as long as each secret of `server` is still named once.
- **T5, the services work.** One table with the exact command of mysql, seaweedfs and seaweedfs-init, the exact health check of caddy, seaweedfs, mailpit, lgtm and server, and the exact ports of every service. Today a storage without `-s3`, a check `echo ok` and a wrong container port stay green. The checks of single words that this table makes needless go away.
- **T6, buckets.** The command of seaweedfs-init starts with `set -e`, so a bucket that cannot be made ends the run red. It is part of the table of T5 and red today.
- **T7, a link in place of a folder.** When secrets/ or docker/mysql is a link, the generator ends with 1, names it, and writes nothing there. Red today.
- **T8, small rows.** A refused run on a new machine writes no env/dev.env. A comment with `=` in the example is not copied into an old env/dev.env. An old env/dev.env that ends with a line end gets no empty line. The ending PASS counts as the name of a secret. No service has `privileged`, `devices` or `cap_add`.

## For the builder

- **B1** `set -e` as the first line of the command of seaweedfs-init in compose.yaml (T6).
- **B2** The generator refuses a link in place of secrets/ and docker/mysql (T7).
- **B3** The comment above KEYS in app/src/cli/secrets.rs names every value that a provider hands out: whatsapp_token, content_instagram_token, google_business_token, sms_auth_token (Twilio) and whatsapp_app_secret (Meta). The easiest true form wins.

## Looked at and left as it is

- Two runs at the same moment were tried 150 times: one may end with 1, the files always fit together. No lock is needed.
- The lengths of the random values, the names in MODULES, the data folder of seaweedfs and the number of retries: a change there is seen in the review, and nothing breaks without a word.
