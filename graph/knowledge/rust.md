# Knowledge: Rust

## K-rust-001 — A Debug text writes a line end as two signs
- Status: PROVEN
- Verified: 2026-12-31 · Source: failing test of T003
- Detail: `first\ntoken: X` holds the word `ntoken`. A search for names in such a text must know the escaped forms of line end and tab.

## K-rust-002 — A request that is cancelled or panics leaves middleware early
- Status: PROVEN
- Verified: 2026-12-31 · Source: audit of T003 over TCP
- Detail: code after `next.run(..).await` never runs. A guard that writes on drop does.

## K-rust-003 — catch_unwind does not silence the panic text
- Status: PROVEN
- Verified: 2026-12-31 · Source: audit of T003
- Detail: the hook prints the text to stderr first. A secret in it is out. One hook for the whole process writes a safe line.

## K-rust-004 — serde_yaml_ng has no repeated anchors and an advisory
- Status: PROVEN
- Verified: 2026-12-31 · Source: T010, T037 spec attack
- Detail: use saphyr. The advisory is RUSTSEC-2024-0449 of unsafe-libyaml.

## K-rust-005 — sqlx needs tls-rustls for a fresh MySQL 8.4
- Status: PROVEN
- Verified: 2026-12-31 · Source: auditor of T019
- Detail: without TLS the first login of a new server is refused.

## K-rust-006 — The error text of serde_json can show the value that it refused
- Status: PROVEN
- Verified: 2027-01-01 · Source: test writer 2 of t-916
- Detail: never pass it on when the file holds a secret. Say only which file is wrong.

## K-rust-007 — `fs::write` and `set_permissions` follow a link, `create_new` does not
- Status: PROVEN
- Verified: 2027-01-01 · Source: security check of t-916, a link that took 41 passwords into a tracked file
- Detail: a program that writes secrets looks at the file, its folder and the folders above it with `is_symlink()` before it writes anything.

## K-rust-008 — The quotes of `?text` protect a secret in a log line: do not remove them for looks
- Status: PROVEN
- Verified: 2027-01-01 · Source: audit, two security rounds, three builders and writers of t-917
- Detail: `?` writes a line break as two signs, so a rule that ends at white space hides the whole secret, and it keeps a text that is JSON from being read as JSON. As a plain field both show a password. Two repairs each opened a new gap: a wider rule swallowed the name of a later secret, and writing the breaks out missed a cause that is JSON. When the way a text is written changes, run old and new side by side: the break before, inside and behind the secret, and the whole text as a JSON object and list.

## K-rust-009 — A supervisor on tokio: six traps
- Status: PROVEN
- Verified: 2027-01-01 · Source: t-919 (T006), attacker, two audits, security step
- Detail: (1) A dropped or aborted outer task lets its inner task go on; abort it in a `Drop`, and wait for it by a sender that each inner task holds. (2) A panic hook set at each call makes a chain that overflows the stack: `Once`. (3) "Is this panic mine" belongs in a `task_local`; a thread flag over an await leaks the text, `task::try_id()` silences all. It does not reach `spawn_blocking`. `guarded` passes on the tracing span and not the OpenTelemetry context: put `with_context` on the future inside of it. (4) When the hook is silent, the log line must not depend on the caller that waits: after a timeout nobody waits. Log in a small task, never in the hook or a `Drop`. (5) The supervisor can die too: `watch::Sender::is_closed()` shows it. (6) `stop()` by `watch` and `closed()` works for each call, `Notify` and a taken JoinHandle do not.
- From t-929: a `timeout` around `guarded` ends the work where it waits, and only what the work has spawned itself goes on. A task that holds a `watch::Sender` is the simplest mark of a running read: when it ends in any way, the receivers see it.

## K-rust-010 — Catch the log of a tokio runtime with many threads in a test
- Status: PROVEN
- Verified: 2027-01-01 · Source: crates/kernel/tests/workers/tools.rs, 20 runs
- Detail: `on_thread_start` with `mem::forget(dispatcher::set_default(..))` gives each thread the log of this one test, without a global subscriber. With a paused clock never act in the millisecond in which a round ends.

## K-rust-011 — sqlx 0.9.1 with MySQL: a dropped caller dirties the pool, and five smaller traps
- Status: PROVEN
- Verified: 2027-01-01 · Source: t-925 (T020), security, attacker, test writer; crates/kernel/tests/db/dropped.rs
- Detail: (1) sqlx knows of a transaction only after the answer of BEGIN. A future dropped before gives back a connection with an open transaction, and the next write of another caller is answered Ok and lost (27 of 400). Dropped in the first prepare, the place never comes back. `after_release` with ROLLBACK and a limit of 1 second repairs both; it gives a fixed error text, because sqlx logs it and the late answer of MySQL can hold a row. (2) After that the limit of the pool no longer counts a statement that MySQL still runs: `MAX_USER_CONNECTIONS` for each user (answers 1226, not 1203). (3) The session gets PIPES_AS_CONCAT and IGNORE_SPACE: set `sql_mode` again in `after_connect`; there is one such hook, a second call replaces the first. (4) `AsyncFnOnce` with borrowed values is not `Send` enough for `tokio::spawn`: take a boxed future. (5) `tls-rustls` means ring, aws-lc-rs needs `tls-rustls-aws-lc-rs`. (6) `{:?}` of `connect_options()` shows the password. A session variable and GET_LOCK stay for the next caller: `detach()` for both.

## K-rust-012 — MySQL 8.4: what its errors and locks really do
- Status: PROVEN
- Verified: 2027-01-01 · Source: t-925, attacker, security and builder on a real server
- Detail: after 1213 the transaction has ended, and what the same work writes then is saved at once. 1411 shows the value of a row, 1064 quotes the file from the fault on. `CREATE TABLE IF NOT EXISTS` needs the CREATE right also when the table is there (1142). A migration file that leaves a transaction open loses its rows and its ledger line, and the run still says applied. GET_LOCK stays until the running statement of a lost client ends; KILL QUERY on a waiting GET_LOCK gives 1317, not NULL.

## K-rust-013 — ORDER BY with a JSON or TEXT column fails as soon as one value is over 256 KB
- Status: PROVEN
- Verified: 2027-01-01 · Source: t-926, security, auditor; crates/kernel/src/messaging/relay.rs `read_batch`
- Detail: signature `mysql 1038`. When MySQL sorts instead of reading by the key, a value larger than `sort_buffer_size` cannot be sorted. Whether it sorts depends on the number of rows and the statistics: one large row alone is green, 10 or 99 small ones beside it are red. Repair: read the ids in their order first (with the lock), then the rows of these ids. It works without the key too. A test fixes the statistics with `STATS_AUTO_RECALC = 0`, or it is green by luck. Also proven there: the ROLLBACK at the release clears a lone SET TRANSACTION; `Pool::close()` closes at the call, so a `Drop` can use it; sqlx `json` and `time` add sqlx-postgres and sqlx-sqlite to Cargo.lock without building them; `derive(FromRow)` needs the feature `derive`.

## K-rust-014 — The memory of a picture: `image` 0.25 and its decoders count only a part of it
- Status: PROVEN
- Verified: 2027-01-01 · Source: t-927 (T008), attacker, three test writers, three builders; crates/kernel/src/pictures.rs
- Detail: (1) Lanczos3 takes 16 bytes x old width x new height: a limit on the width alone let 3200x15000 take 550 MB. (2) `into_decoder()` unpacks the colour profile of a PNG before `set_limits`: a file of 100x100 took 525 MB; the limits stand on the `ImageReader` first. (3) zune-jpeg keeps the coefficients of a progressive JPEG (2 bytes each) and of a baseline one in several scans (4 bytes each); `Limits` do not see them. (4) A lossless WebP takes 4 bytes for each pixel beside the picture, a lossy one is decoded by the size of its inner frame. (5) The WebP encoder takes 573 MB for noise of 1600x16000, with `low_memory` 175 MB; with alpha 39 bytes for each pixel, and the largest copy is still held while a smaller one is written. (6) Half a JPEG passes as good: look for the end mark after the start of the scan; phones write bytes behind it. (7) The finished copies stay in memory until the end: the same large clear width three times took 198.5 MB where once takes 182. Without alpha the encoder takes 7 to 8 bytes for each pixel. Its check of the quality lets NaN pass. (8) image-webp 0.2.5 reads a chunk that starts up to 10 bytes behind the RIFF end, and without `VP8X` it takes the first pixel chunk: cut the file at that end and allow exactly one. Measure `VmHWM` in a child process, with noise, tall and flat forms.

## K-rust-015 — axum 0.8 and OpenTelemetry 0.33 behind one router
- Status: PROVEN
- Verified: 2027-01-01 · Source: t-927 (T004, T005), tests create_service and telemetry
- Detail: axum writes `Allow` behind the layers of `Router::layer`; only a router around it (`fallback_service`) can take it away, and `MatchedPath` stays right. `method_not_allowed_fallback` reaches only routes that are there already. The SDK reads service name, resource and sampler from the process unless the code sets them; headers, queue sizes and compression always. `with_endpoint` takes the full address with `/v1/traces`. The propagator takes a trace id that is too short: check the 55 characters first. Lines of hyper, reqwest and opentelemetry must not be exported, each export would make new ones. The blocking client is built on a plain thread and with `no_proxy()`. The buckets of the SDK are for milliseconds. The log queue counts 2,048 lines, not bytes: with the query and headers of a stranger it took 2.4 GB, and 0.7 GB with a healthy collector (a query of 60 KB becomes 1 MB as `AnyValue`); limit a line before `emit`. With 8,192 bytes of text a full queue takes 255 MB at most; but a field that is a JSON list of `{}` takes 613 MB, so never log foreign text as a field of its own. A panic on the blocking pool is seen by a thread-local that the hook asks, not by a task-local.

## K-rust-016 — A `timeout` inside a sqlx transaction does not end a running statement
- Status: PROVEN
- Verified: 2027-01-02 · Source: attacker of t-928, on a real server
- Detail: the rollback waits for the statement: 24.8 s at `SLEEP(25)`. Put the limit around the whole transaction and drop it, then the next caller comes after 1 s. Note the phase beside it: at COMMIT nobody knows whether it was saved. MySQL runs the dropped statement to its end, and a DROP DATABASE of the next start waits for it (five reruns took 30 s). In a test let `SELECT GET_LOCK(DATABASE(), 60)` hang on a lock that the test holds: it ends with the test.

## K-rust-017 — A queue worker that sleeps until the next due row can spin
- Status: PROVEN
- Verified: 2027-01-02 · Source: attacker of t-928
- Detail: a due row that is held back gives a wait of 0: 1,600 to 2,800 statements a second, and all tests are green. Look only at rows that become due later. Count the statements of the schema in `performance_schema.events_statements_summary_by_digest`. That table has 10,000 places, which dropped schemas keep, and it does not see the prepared statements of sqlx. Better: `events_statements_summary_by_thread_by_event_name` joined to `threads.processlist_db`, which counts by connection. It sees only connections that stay open. A row that always fails before its try is counted needs a later time too, or it stays first for ever.

## K-rust-018 — Compare an id inside a JSON column with a list of ids
- Status: PROVEN
- Verified: 2027-01-02 · Source: builder of t-928; crates/kernel/src/messaging/dead.rs
- Detail: `payload->'$.data.x' MEMBER OF(CAST(? AS JSON))` with one bound JSON array. An empty array and a missing field match nothing, the comparison is exact (no collation), and the number of placeholders stays fixed. MySQL reads the whole table for it.

## K-rust-019 — A proxy that goes silent tests the limit of the pool, not the one of a step
- Status: PROVEN
- Verified: 2027-01-02 · Source: auditor of t-928
- Detail: the silence meets the getting of a connection first, and the 5 s of the pool end it (`pool timed out`). To test a limit around a statement, lock its row from another transaction. Name the whole key and use a READ COMMITTED pool: with a part of the key the lock holds the whole queue.

## K-rust-020 — A dropped transaction keeps its locks while MySQL runs its statement
- Status: PROVEN
- Verified: 2027-01-02 · Source: security of t-928, `SELECT SLEEP(170)` in a subscriber with a limit of 50 s
- Detail: the next try waits at its first INSERT for the same key. When that wait is an error of our own, nobody counts it, and it repeats until the old statement ends. Give the steps before the work a short limit of their own, from outside, and bring the event back later than the time that it held the worker. Each dropped try leaves one waiting INSERT for 50 s: 38 connections for a pool of 10 with four stuck events and a wait of 2 s. When the old statement ends, the INSERT that waits can fail with 1213: an error of our own step too. `SET_VAR(innodb_lock_wait_timeout)` is refused (warning 3637). The INSERT of the dropped try waits on in MySQL too, so `data_locks` shows WAITING when no delivery is in work: a test looks at the lease.

## K-rust-021 — What `jsonwebtoken` 10 does not check by itself
- Status: PROVEN
- Verified: 2027-01-02 · Source: test writer of t-929, `validation.rs` of 10.4.0 and planted faults
- Detail: `nbf` is not checked; a token without `aud` or `iss` passes, and so does a list as `iss`. Set `validate_nbf` and `set_required_spec_claims(["exp", "iss", "aud"])`, check that `iss` is a text, and name the algorithm yourself. Its error text shows the `alg` that a stranger sent: log a word of your own. The default leeway is 60 s. In a test a P-384 key in PKCS #8 without its public point is enough for `from_ec_der` with `aws_lc_rs`. 10.4 ignores a `crit` in a signed head, and an `exp` with a fraction is refused.

## K-rust-022 — The graceful shutdown of axum waits without end for half a request
- Status: PROVEN
- Verified: 2027-01-02 · Source: attacker of t-929, axum 0.8.9 over real TCP
- Detail: an unused or idle connection is closed at once. Half a header, half a body of another type than JSON, a stream and a route that hangs hold it for ever. It needs a limit of its own, and `main` must not return while the stop runs. It never gives an error.
- After the limit: the open connections live on and begin new requests. Close a door before the wait for the running ones. The request counts first and looks at the door after that, and the shutdown closes first and reads the count after that (0 faults in 450,000 tries, 36 with the order swapped). A body that is not JSON is read behind the door and can still begin late.
- In a test with TCP and the paused clock: pause only after the bytes are read, and `tokio::time::resume()` before the next traffic.

## K-rust-023 — A cooldown that counts for the first read locks everybody out
- Status: PROVEN
- Verified: 2027-01-02 · Source: attacker of t-929
- Detail: keys are read at most once in 30 s, and the first caller left during the read: every good token was refused for 30 s. Mark the time at the end of a read, let the read run in a task of its own, and let the cooldown hold only while there are keys.

## K-rust-024 — The paused clock of tokio and a real MySQL in one test
- Status: PROVEN
- Verified: 2027-01-02 · Source: attacker, auditor and test writers of t-931
- Detail: tokio moves a paused clock by itself while MySQL answers, so every read through a pool ends in a timeout (50 of 50). It does not while a `spawn_blocking` task runs: hold one, pause, and move the clock by hand. The limits of the pool run on that clock too, so wait for the state and not for a time: `yield_now()` until 100 turns in a row have `pool.num_idle() == pool.size()`. 25 s became 0.2 s. A proxy that adds 5 ms before MySQL shows tests that depend on real time, where 30 runs beside a busy machine showed nothing.
- A loop that never waits stands the paused clock still: the test hangs, and no `tokio::time::timeout` ends it. `watch::Receiver::wait_for` gives an error at once when its sender is dropped: let the job hold a sender of its own.

## K-rust-025 — serde reads a struct from a JSON list too, in the order of its fields
- Status: PROVEN
- Verified: 2027-01-02 · Source: security of t-931
- Detail: `["ana","guess"]` fills `SignIn { email, password }`. A check that looks for a key in the raw JSON misses it: 200 of 200 guesses passed a limit by e-mail. The same with `serde(alias)`, a nested object, a field whose type takes more than a text, and a `Vec`. A struct with `flatten` refuses a list. Send a guard each form that the reader behind it accepts.

## K-rust-026 — A unit of work that can run again: closures, transactions and INSERT IGNORE
- Status: PROVEN
- Verified: 2027-01-02 · Source: attacker, builder and auditor of t-931
- Detail: `FnMut(&mut Tx<'a>) -> DbFuture` needs the `'a` of its caller; with `Tx<'static>` nothing can be borrowed (E0597). A method with `&mut self` cannot be called from an `FnMut` that gives a future: take `&self` and a lock inside. `pool.begin_with("SET SESSION ...; BEGIN")` sets up one transaction in one go.
- `INSERT IGNORE` cuts a text that is too long and then calls it a duplicate: check the length before. After it has met a duplicate it keeps a lock on that row, at READ COMMITTED too. After a rollback, 8 or more callers that wait on one key use up 5 deadlock tries.
- A named lock that only `after_release` frees is still taken for the next call (2 of 200): call `RELEASE_LOCK`. A MyISAM table in a trigger hides a deadlock of InnoDB (1205 after 50 s): count tries with an InnoDB AUTO_INCREMENT, which a rollback does not take back. `DATETIME(3)` rounds to the nearest millisecond.

## K-rust-027 — SKIP LOCKED with NOT EXISTS on a lease does not keep two rows of one group apart
- Status: PROVEN
- Verified: 2027-01-02 · Source: builder of t-931, two MySQL sessions; `consumer_order` was red once
- Detail: the second worker skips the row that the first one is taking, and does not see its lease before the COMMIT. So it takes the next row of the same group. Our queue holds a lock in the process around the whole take with its COMMIT (`taking` in `queue_worker.rs`), so this needs two servers. The red test had two events of one order swapped: see K-rust-028.

## K-rust-028 — A take that finds nothing keeps its locks until the late ROLLBACK
- Status: PROVEN
- Verified: 2027-01-02 · Source: attacker of t-932, MySQL 8.4.13, `performance_schema.data_locks`
- Detail: at READ COMMITTED InnoDB lets go of rows that the plain WHERE refuses, but rows that a `NOT EXISTS` (antijoin) refuses stay locked until the end of the transaction (299 of 300). A dropped sqlx transaction ends only when its connection is used again. `SKIP LOCKED` of the next take leaves these rows out without a word: another order, or a standstill. End a transaction before you return, and do not skip where the order matters.
- To hold the clean-up of a pool in a test, without luck and without a change in `src`: `pool.options().clone().after_release(hook).connect_lazy_with((*pool.connect_options()).clone())`.
- Do not only take `SKIP LOCKED` out: `SELECT ... FOR UPDATE` by a secondary index locks the entry and then the row, a DELETE by the primary key the row and then the entry, and the two end in 1213 (test writer of t-932: 4, 18 and 18 outages under load, 0 before). Look without a lock, then claim one row by its primary key and check it again. All old tests were green over this deadlock: run a repair of a queue once under load and read the log.
