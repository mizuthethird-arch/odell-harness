# Knowledge: barpraza-server
What the build taught about the plan. The number in front is the one of the Coordinator's list. The plan itself is corrected in one batch later; until then these lines win over it.

## K-barpraza-001 — standing rules for every task
- Status: REPORTED-ONLY where a task has not merged yet, else PROVEN by its tests
- Verified: 2026-12-31 · Source: reports of the testers, builders and auditors
- Detail:
  - (9) STANDING RULE (global rule of the plan and first prompt): every task may add the `mod` and `pub use` lines for its own files, the crates it needs from F-EDG-CRATES in the root and crate Cargo.toml, and Cargo.lock. Reason: after T001 no task could write them (found by the auditor; E0432, E0433 tried).
  - (7) In general: a builder may add a crate that F-EDG-CRATES allows to the root and crate Cargo.toml, with Cargo.lock; write lists need not name it (T010.A04 and A06 are the first case).
  - (20) STANDING RULE for tests: green with the default number of threads too, not only with RUST_TEST_THREADS=1; tests that log or read process state share a lock.
  - (31) Every closing atom: pull request to `dev`, not to main; a security check before the merge; the feature branch is deleted after it. Entry atoms: branch from the newest dev. The last task of a phase (its gate) opens the pull request dev -> main. T037: CI runs on pull requests to dev and to main.
  - (48) STANDING RULE: a type that holds a secret (token, PIN, password, cookie, code) derives no Debug, or writes one that hides it. Secrets go into log fields by name, never into the text of a message. Error texts do not put a reason after a secret word and a colon.
  - (40) T003 and later: never log {:?} of EventEnvelope or AppError; causes of database and HTTP errors carry row values.
  - (43) T037: new package versions wait some days before we take them.
  - (19) own_value and module_value do not check the value: each module checks its own (not empty, URL). Every module's config atom says so.

## K-barpraza-002 — corrections of the kernel tasks T002 to T009
- Status: REPORTED-ONLY where a task has not merged yet, else PROVEN by its tests
- Verified: 2026-12-31 · Source: reports of the testers, builders and auditors
- Detail:
  - (1) T002: ledger shared/packages/service-kit config.test.ts #1 and #5 `adapted`: RABBITMQ_URL has gone; #5 checks the name with TRUST_PROXY and that the value is nowhere. errors test #7 `adapted`: four Box<dyn Error> rows, same 500 body.
  - (2) T002: F-EDG-MODCONF and A02, A05: load_config(&source), own_value(&source, name), module_value(&source, module, name), load_config_from_env().
  - (8) T002.A06/A07: one new test every_code_has_its_status in errors.rs (11 instead of 10); config 15, config_modules 2.
  - (26) T002 proofs: config 24, config_modules 4, errors 13.
  - (18) T005 (json_body): a body of another content type is skipped and the route answers validation_error, as in the original; today 415 and 422 give 400 bad_request. A bare JSON string is refused, as Express does.
  - (39) T005: every 500 has a fixed text, also from AppError::new(Internal, ..). 100 KB body limit before parsing (T005, T024).
  - (32) T003: proofs redact 9, logging 22, logging_redaction 25 (plus rows for keys with a dot). F-EDG-SECRETWORDS: `code` is a word in redact(), in log lines only the whole name; the dot separates words. Ledger: logging-redaction #2, #7, #11, #12, #16, #17 `adapted`.
  - (46) T003 after the audit: more secret words (api_key, passwd, pwd, jwt, otp, cvv, cvc, card number, bp_session), plain text `password: x`, Basic, user:password@ in URLs; `code` hides no whole text. Aborted and panicking requests write a line. Accepted differences: no pid, hostname, req.params, remoteAddress; err {message, causes}.
  - (49) T003, limits known and accepted: field names pass, tokens, sid, session; "password is x"; Token("x"); https://TOKEN@host; the part of a value without quotes after a tab or line break; the password of a URL with a line break in it, in a message or a field (the cause of an AppError hides it, because it is written with `?`): T050 trims what it reads from a file; in the cause of an AppError the end of a later password that holds an `@`, when a URL with a port and line breaks without a space stand before it.
  - (33) T004: opens the OpenTelemetry span of each request (T003 only reads the active one); may write logging.rs for that if telemetry.rs is not enough.
  - (50) T004: repeat the ledger case "lines sent to OpenTelemetry carry no secret of a request that fails" with a real exporter (bearer, cookie, identity header, ?token= in the url), not only a top-level password.
  - (58) T003/T004: the ledger row logging-redaction #17 moves to T004 (real exporter); in T003 its test is now every_writer_gets_the_scrubbed_line_of_a_request_that_fails.
  - (51) T003/T009: the request id of the layer is a RequestId (Clone) in the request extensions, and the header x-request-id of the request holds the same value; T009 and the audit read it from there.
  - (35) T006: 13 tests instead of 4. Rules added by Kai: (b) after a panic a worker pauses 1 s like after an ended round; (c) two rounds of one worker never overlap, abort ends its round too; (d) guarded() keeps the text of a panic out of stderr. (a) error.rs gets a way to read the cause (T006 may write it), T026 uses it for last_error. (e) auditor and T038: all locks go through lock().
  - (44) T003 proofs: 9, 22, 28. T006: 35. A worker that panics: the pause counts as stopped, and each panic counts for "more than 3 restarts in a minute", so readiness (T007) sees it.
  - (47) T046: one panic hook for the whole process: a panic of a request writes one scrubbed log line, nothing raw on stderr. Not in T006, because the text of a failed test would be gone. It builds on the hook of `kernel::workers`.
  - (59) T006 is built (t-919), 35 tests; the proofs of the plan say 4. For the tasks that use it: a round of `supervise` that ends well has no pause, so the round itself must wait, and a message that panics must not come again at once (T023, T025, T026, with a test in T026); `guarded` does not reach `spawn_blocking` or an inner `tokio::spawn`, never put their JoinError into `AppError::internal` (T008, T046); `cause()` is raw text, `last_error` holds a fixed kind (T026); `stop()` is never called from a round of the same worker. T007: a worker whose supervisor died stays named until the process starts again; a round that ended well with blocked guarded work has no name; tests look only for their own names; take the rows of t-922 along.
  - (22) Known and accepted: our events may carry times with an offset; the original asks for Z. Producers write Z (kernel clock).

## K-barpraza-003 — corrections of the contract tasks T010 to T018
- Status: REPORTED-ONLY where a task has not merged yet, else PROVEN by its tests
- Verified: 2026-12-31 · Source: reports of the testers, builders and auditors
- Detail:
  - (5) T010.A06 also writes order.created in events/ordering.rs (original case notify-events #1 needs it); T012.A04 no longer lists it as new.
  - (21) T010.A04: the YAML library must know repeated anchors (serde_yaml_ng does not; the renaming of the text leaves). F-EDG-YAML and F-EDG-CRATES name the new crate once the builder has tried it. Errors of parse name the place in the contract, never a field name of the body.
  - (25) F-EDG-CRATES, F-EDG-YAML: saphyr 0.5.0 (pinned) in place of serde_yaml_ng. T010 proofs: openapi_loader 13, events_core 21. T037: the advisory check covers saphyr.
  - (30) T011 to T016: tests share crates/contracts/tests/common/mod.rs (made by T012); their builders add one line for each type to check_struct in events/mod.rs, in alphabetical order. A conflict there: both sides stay (the reviewer may solve it).
  - (61) Error codes: the ports of T018 name codes that `ErrorCode` of the kernel does not have yet (job_running, no_open_shift, nothing_to_pay, provider_error, order_total_unavailable, no_device, send_failed, no_consent …). Each module task adds the codes it refuses with and their row in crates/kernel/tests/errors.rs; split_open stands since T018. `ErrorEnvelope` of identity.yaml has a closed list of 9 codes: /staff/auth/password/reset documents invalid_link and link_expired with it (old and frozen, T074 knows it).
  - (62) Ports (t-924): a provider that did not answer is `Unavailable`, never `Refused(send_failed)` (T200 and the modules that send). The lists in `CustomerData` of growth, booking and channels have no names in the facts: T259, T268, T282 fix them. A sample of a `PortValue` holds no number in its free rows. T200: `send_direct` and `send_message` take a key; the same key never sends twice and gives the same answer, so notify keeps it with the row; a 4xx of the provider is `Refused(send_failed)`, a 5xx or no answer `Unavailable` (its atom A02 wants send_failed for 500 too: wrong). `send_review_request`: one for an order. T008, T024: `ErrorCode::Unavailable` (503) stands since t-924 and becomes `PortError::Unavailable`. T226: an unknown flag is `Ok(false)`, a failing bucket is `Ok` with the status failed.
  - (60) With CONTRACTS_DIR set, `loader_names_the_missing_file` is always red: run the unchanged documents first. The originals of bp-shared are on its branch `dev`. `permission_keys` is one text of keys joined with commas.
  - (63) From the security step of t-924, for later tasks; the full list is in agents/factory/tasks/t-924.md: T067 and T074 `no-store`; T074 the link of a removed person shows nothing; T141 `NotFound` for an order of another venue; T153, T161, T228 a key holds 24 hours; T167 a `payment_id` of another order is refused; T190 the order ids come only from the same customer; T200 the key belongs to the calling module, and the same key with another message is refused.
  - (64) An error text of serde_json can show the value. A module that reads a port value from JSON logs the kind and the place, never that text. It logs ids, never a whole value with `{:?}`.
  - (65) F-ORD-STATE names no move from `open` to `cancelled`, but the ticket answers (/api/393, /api/395) list the status `cancelled`. Settle it before `OrderingPort::cancel` is built.
  - (34) T020/T022 outbox: contracts check_schema builds its validator for every event; keep one per type.
  - (41) Replaces 16: the contract documents go into the binary (include_str!), CONTRACTS_DIR only for tests. T017 or T320.
  - (16) production.image / T010: the server finds the contract files through CARGO_MANIFEST_DIR of the build; the image sets CONTRACTS_DIR and holds the files. contract checks at run time (events) need asyncapi.yaml.

## K-barpraza-004 — corrections of the database and container tasks T019 to T036
- Status: REPORTED-ONLY where a task has not merged yet, else PROVEN by its tests
- Verified: 2026-12-31 · Source: reports of the testers, builders and auditors
- Detail:
  - (6) T019.A03 also changes compose.yaml, service workspace: networks [default, test], BP_TEST_MYSQL_URL to mysql-test:3306. The network `test` has the fixed name barpraza-test in compose.yaml and compose.test.yaml (tried: works in both orders). T029 keeps it.
  - (28) T019.A03: test-db.sh tries three times, passes -p barpraza-test and --no-recreate.
  - (29) Later, small (T033 dev-tools): test-db.sh warns when the running test database has another configuration than compose.test.yaml (config --hash against the label), and prints the `down` command. Never restarts by itself.
  - (66) From t-925, the full list is in agents/factory/tasks/t-925.md, "For later tasks" and "After the security step": T022 adds 1226 to the codes of `Unavailable` and uses SET TRANSACTION without SESSION; T026 needs `db.rs` in its file list and keeps the hook of the pool; T030 sends only `check` to `check()`, escapes control characters, and decides `lock_wait_timeout`; T035 gives each user `MAX_USER_CONNECTIONS` and the migrate step its own user with CREATE; migration files hold no password, no open transaction, no PREPARE. 0003 adds only inbox(received_at): T021.A05 and F-EDG-OUTBOXDDL name two keys.
  - (67) From t-926, the full list is in agents/factory/tasks/t-926.md: T023 (an event can come twice, older after newer; never hold a bus connection while asking for one of the module; `relay::signal`), T026 (queue names `[a-z0-9._]`), T030 (limit around `stop()`, size of the bus pool, relays stop before the lock is given back), T141 (key on inbox), F-EDG-FORGET (outbox, audit details, dead rows), each module (no link in an audit entry, a length limit for each text that reaches an event). Plan: F-EDG-BUSFLOW without INSERT IGNORE, `start_relay` with the name of the module, T025.A02 with a proxy.
  - (68) From t-927, the full list is in agents/factory/tasks/t-927.md: every module never logs foreign text as a field of its own and puts personal data into the body, never into a query; T120, T185 and T235 limit the upload to about 8 MB before `webp_copies`; T007 has `run_to_end`; T024 has the rate limit that stops one stranger with 103 open sign-ins; T030 has the time limits for slow headers and bodies. Plan: T008.A05 with a box average before Lanczos3, T004.A03 and F-MNY-KIT with `counter(module, name, description)`. The CI runs every test twice, for the result and for the coverage: make that one run before T043.
  - (69) From t-928, the full list is in agents/factory/tasks/t-928.md: every module: a subscriber never blocks its thread, its statements end by themselves, and the text of its error holds no data of a person; an event type stands in one queue of a module only. T030: NODE_ENV=production in the compose file of the venue with a test, a name in BUS_PAUSED_QUEUES that no queue has is refused, so are `PerOrder(0)` and a `retry_every` of 0. T035: about two more connections for each place of a queue in `MAX_USER_CONNECTIONS`. T305: `whatsapp.message_received`, the note of a guest in `order.items_sent` and `last4` are not emptied by `forget_person`. The route of the dead messages needs pages. Plan: F-EDG-BUSFLOW with a plain INSERT and 1062, T027 and T169.A06 without `FixedClock`, T026.A04 and T028.A02 with the proxy.
  - (27) T020, T034: sqlx needs the feature tls-rustls (tried by the auditor: without TLS a freshly started MySQL 8.4 refuses the login). F-EDG-CRATES and F-EDG-POOLS name it.
  - (45) T020: an error of the database keeps its MySQL code and drops its text, because the text can hold values of a row.
  - (3) T007, T024, T035, T036: write lists need the mod.rs / lib.rs with the re-exports.
  - (10) T001: app has src/lib.rs (T029, T030, T297, T326, T331 test code of app); workspace has profiles: [tools]; about 14 more tests (limits, filters, test-db, versions, uid, resolver, clippy, module borders).
  - (4) T001: A08 also writes compose.yaml (service workspace) and Cargo.lock; T029 adds services.
  - (12) T029 also adds *.profraw to .gitignore (coverage run of T002). T029 may add docker/mysql/01-databases.sql and env/dev.env to .gitignore (the repository is public, the files hold passwords). T001's test on .gitignore allows more lines.
  - (13) T308.A05 reads secrets/db_password_<module>.txt, mounted as <module>_db_password (F-MNY-SECRETS); the names of T029 stay.
  - (14) p256 joins F-EDG-CRATES (F-IDN-CRYPTO needs it). GOOGLE_CLIENT_SECRET is not generated: it comes from the provider, the Owner puts it in.
  - (15) customer_phone_pepper is in the generator's list (F-PRD-KEYS, T187).
  - (17) T001.A08: no MySQL client in the workspace image (default-mysql-client is MariaDB and cannot sign in to 8.4; nobody uses it; F-PRD-BACKUP runs mysqldump in the MySQL container).
  - (24) F-PRD-BACKUP: say that mysqldump runs inside the MySQL container. meta/workspace no longer names a client.
  - (36) T029: the workspace container does not see secrets/ and docker/mysql/ (masked); only `make secrets` mounts them. .git read-only there. .gitignore also *.key, .env.local.
  - (42) T029: the tests of app read YAML with saphyr; serde_yaml_ng leaves the root Cargo.toml.
  - (38) T030: NODE_ENV must be set, no silent "development" at a public address; TRUST_PROXY refuses 0.0.0.0/0 and more than a few hops; empty own secrets are refused. Secret files: regular file, at most 64 KB.

## K-barpraza-005 — corrections of the CI and Makefile tasks T037 and T038
- Status: REPORTED-ONLY where a task has not merged yet, else PROVEN by its tests
- Verified: 2026-12-31 · Source: reports of the testers, builders and auditors
- Detail:
  - (11) T037: check that a checkout owned by another uid than 1000 works in the workspace image. make coverage ends with 2, not 1.
  - (23) T037: test that make lint keeps `-D warnings`. T038: test the guards against an empty list of tests and a missing m=. container.rs:234 comment: the MariaDB client refuses the certificate of MySQL by default (it can sign in with a flag).
  - (37) T038: the Makefile accepts m only when it is an existing crate folder, refuses names outside [a-z0-9_-], and cargo runs with --locked. T037: --locked in CI too.
  - (52) T037 is split (Owner's order, D-005). T037a NOW, needs only T001 and T019: A02 + A03 without the parts that need later tasks: ci.yml on pull requests to dev and main and on pushes to both; fmt --check, clippy -D warnings, build --locked, tests with default threads and with RUST_TEST_THREADS=1, test database of T019, coverage per crate, gitleaks over the whole history, cargo audit, a check that commits carry no attribution and only the noreply address; actions pinned to 40 hex digits; rights read only. T037b in its old place: pre-push hook, gate_sources, gate_reports, contracts checksums, renovate. T001's private address in two old commits is a known exception by commit id.
  - (53) T037 in the plan: one job `ci` instead of one job for each crate; base branch dev; no exception by path for test keys; A02 has 12 cases left after T037a (list in agents/factory/tasks/t-037.md); T037.A08 counts a file with 0 tests as not run. T038 adds steps to ci.yml, no layers.yml.
  - (54) The kind of a test is the name of its file: `unit_*` (and tests in src/, doc tests), `smoke`, `e2e_*`, every other name is integration. CI shows each kind as its own step (Owner, 2026-12-31). A test of a pure function therefore belongs into a file `unit_*`; the plan's `config.rs`, `errors.rs` and `redact.rs` count as integration until T038 sorts them. T038 adds no steps for the layers any more, only its gate.
  - (55) T038: `make integration m=` still runs `e2e_*` files; the Makefile filters only `unit_*` and `smoke`. T038 also refuses a unit file that holds 0 tests.
  - (56) Rest of T037: service-ci 12 (keep the report 14 days) needs an upload step; two tests of T037a allow only words of make with a step each. Decide it in the sheet of that task.
  - (57) T003: `password:` with an unquoted value on the next line stays visible, by rule. No test yet for: the search at the end of a hidden value, a written \r as line end, `\token` kept whole, an escape before `card number`, a code cut off at the end of the text, backslashes before the closing quote of a code.
