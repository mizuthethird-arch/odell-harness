# Graph index (L1)
Routing table only. Format: `| id | keywords / signature | one-line | fetch |`
Rules, budgets and protocol: `graph/README.md`. Keep ≤ 200 lines; prune, do not pad.
Rows below marked EXAMPLE show the format. Replace them with your own entries.

## Pipeline & rules
| id | keywords / signature | one-line | fetch |
|---|---|---|---|
| R-coordinator-001 | brief, atomic, delegate | Coordinator briefs are small and self-contained; agent must start with zero memory | graph/agents/coordinator.md § R-coordinator-001 |
| R-coordinator-002 | interrupt, stop, session, relayed yes | Never interrupt a worker; an answer must be typed in the blocked session | graph/agents/coordinator.md § R-coordinator-002 |
| R-coordinator-003 | pipeline, attackers, auditor, skipped step | Compare the flow with PIPELINE.md before the first task; only agents run tests | graph/agents/coordinator.md § R-coordinator-003 |
| R-coordinator-004 | brief, rule, regression, scrubber | A rule in a brief can cause the fault; have it attacked first | graph/agents/coordinator.md § R-coordinator-004 |
| R-coordinator-005 | spec, task sheet, interface, exit code | A task sheet needs names, places and exit codes | graph/agents/coordinator.md § R-coordinator-005 |
| R-coordinator-006 | message, running session, late, check the report | A message to a working session comes too late | graph/agents/coordinator.md § R-coordinator-006 |
| R-coordinator-007 | green, merge, waiting, owner | Green means merge | graph/agents/coordinator.md § R-coordinator-007 |
| R-coordinator-008 | blocked worker, signal, pull request text, leftovers | Watch for the worker that stops, not only for its success | graph/agents/coordinator.md § R-coordinator-008 |
| R-coordinator-009 | leftover, new fault, before the merge, later task | A fault that the change itself brings in is repaired before the merge | graph/agents/coordinator.md § R-coordinator-009 |
| R-coordinator-010 | repair of a repair, new gap, drop, take back, looks | When a second repair of a wish for looks opens a new gap, drop the wish | graph/agents/coordinator.md § R-coordinator-010 |
| R-coordinator-011 | ci, exit code, green line, notice, mod line, #[path], helper file of tests | Only the line "green: <sha> on dev <sha>" says that the CI is green | graph/agents/coordinator.md § R-coordinator-011 |
| R-coordinator-012 | order of steps, review, full ci, lost run, new head | The reviewer reads before the last full CI, not beside it | graph/agents/coordinator.md § R-coordinator-012 |
| R-coordinator-013 | session, reuse, resume, SendMessage, second order, third round | A helper that has reported gets no second order | graph/agents/coordinator.md § R-coordinator-013 |
| R-test-writer-001 | second writer, blind spot, gap | A second writer finds what the first one cannot see | graph/agents/test-writer.md § R-test-writer-001 |
| R-test-writer-002 | commit, push, lost work | Commit whole files early | graph/agents/test-writer.md § R-test-writer-002 |
| R-test-writer-003 | too strict, second solution, style | Build a second correct solution in another style | graph/agents/test-writer.md § R-test-writer-003 |
| R-test-writer-004 | git config, author, committer, export, address, commit | Set author and committer in the git config of the checkout | graph/agents/test-writer.md § R-test-writer-004 |
| R-test-writer-005 | planted repository, copied script, exclude, red for the wrong reason | Keep the scripts of a planted run out of the planted commits | graph/agents/test-writer.md § R-test-writer-005 |
| R-test-writer-006 | table test, rows, first fault, seen red, collect, assert once | A table test collects its faults and asserts once at the end | graph/agents/test-writer.md § R-test-writer-006 |
| R-test-writer-007 | stand-in, find, two searches, hidden failure | Let a stand-in fail one search at a time | graph/agents/test-writer.md § R-test-writer-007 |
| R-test-writer-008 | planted fault, mutation, wrong solution, message | A wrong solution is wrong in one point only | graph/agents/test-writer.md § R-test-writer-008 |
| R-test-writer-010 | other library, port of tests, compare old and new, planted faults | Run the old and the new test file on the same planted faults | graph/agents/test-writer.md § R-test-writer-010 |
| R-auditor-001 | regression, second round, compare | Compare with the version before, not only with the original | graph/agents/auditor.md § R-auditor-001 |
| R-auditor-002 | planted fault, red for the wrong reason, log | Read the log of a planted red before you count it | graph/agents/auditor.md § R-auditor-002 |
| R-auditor-003 | copied target, CARGO_MANIFEST_DIR, old path, false green | A copied target/ keeps the old path of the repository | graph/agents/auditor.md § R-auditor-003 |
| R-auditor-004 | nested case, abort handle, swap, planted fault, green break | Break the nested case and swap the two handles too | graph/agents/auditor.md § R-auditor-004 |
| R-auditor-005 | planted fault, text twice, count by script | A planted fault hits the first place of a text that stands twice | graph/agents/auditor.md § R-auditor-005 |
| R-auditor-006 | copied target, Executable, exit code, child test, largest accepted size | A copied target/ holds several builds of a test program, and a child prints "ok" into a red log | graph/agents/auditor.md § R-auditor-006 |
| R-auditor-007 | parallel runs, planted faults, same database, own MySQL container | Parallel runs with different faults need names and a MySQL of their own | graph/agents/auditor.md § R-auditor-007 |
| R-auditor-008 | control, planted faults, green case, unshare, mount --bind | Put a case without a fault into every table of planted faults | graph/agents/auditor.md § R-auditor-008 |
| R-attacker-001 | spec attack, red on day one | Look for the day one | graph/agents/attacker.md § R-attacker-001 |
| R-attacker-002 | spec, interface, guess, tester and builder | Walk through the sheet as two strangers | graph/agents/attacker.md § R-attacker-002 |
| R-attacker-003 | guard, bypass, what starts it | Ask what starts the check | graph/agents/attacker.md § R-attacker-003 |
| R-attacker-004 | foreign code, order, build script, trust | Ask at which step foreign code runs first | graph/agents/attacker.md § R-attacker-004 |
| R-attacker-005 | comment, promise, assertion | Hold each comment of a test against its assertions | graph/agents/attacker.md § R-attacker-005 |
| R-attacker-006 | whole chain, real environment, failing tools | Run the wrong solution the way the real place runs it | graph/agents/attacker.md § R-attacker-006 |
| R-attacker-007 | merge, pull request, commit rule, mutants, no test ran | Test each rule about a commit once on a merge | graph/agents/attacker.md § R-attacker-007 |
| R-attacker-008 | starts with, pattern, prefix, regex, comment | For each "starts with" rule, plant a valid start with the searched words behind it | graph/agents/attacker.md § R-attacker-008 |
| R-attacker-009 | decided case, sheet, after the tests, missing row | Hold the cases that were decided after the tests against the tests | graph/agents/attacker.md § R-attacker-009 |
| R-attacker-010 | wrong solutions, environment variable, one build, missing row | Put the wrong solutions behind one environment variable in one build | graph/agents/attacker.md § R-attacker-010 |
| R-backend-engineer-001 | untested rule, report | Name what no test covers | graph/agents/backend-engineer.md § R-backend-engineer-001 |
| R-backend-engineer-002 | comment, only, never, every, audit | Read each "only", "never", "every" and "nothing" of a new comment against the code | graph/agents/backend-engineer.md § R-backend-engineer-002 |
| R-test-writer-011 | kill, PATH, workspace image, missing program, always red | Run the tests once without the programs that the CI image lacks | graph/agents/test-writer.md § R-test-writer-011 |
| R-test-writer-012 | signature, stub, throwaway solution, all and one | Try the signature with a real body before you write many tests against the stub | graph/agents/test-writer.md § R-test-writer-012 |
| R-test-writer-013 | limit, refused, largest accepted size, message of a red test | A limit that refuses needs a row on its good side too | graph/agents/test-writer.md § R-test-writer-013 |
| R-security-specialist-001 | link, folder, bypass, second path, repair | Try a repair with the neighbours of the fault, not only with the fault | graph/agents/security-specialist.md § R-security-specialist-001 |
| R-security-specialist-002 | dropped future, pool, cancel, await | A test of a dropped future proves only the moment at which it drops | graph/agents/security-specialist.md § R-security-specialist-002 |
| R-security-specialist-003 | large value, query plan, number of rows, 1038 | Try a large value among many small ones, not alone | graph/agents/security-specialist.md § R-security-specialist-003 |
| R-reviewer-001 | pull request text, numbers, the rest, all, limits | Hold each "the rest" and each "all" of a pull request text against the list in the code | graph/agents/reviewer.md § R-reviewer-001 |
| R-reviewer-002 | stub, not built, dead assertion, leftover | Search the tests for the text of the stubs after the build | graph/agents/reviewer.md § R-reviewer-002 |
| R-reviewer-003 | timing, control, old constant, probe | Run a repair of timing beside a control with the old constant | graph/agents/reviewer.md § R-reviewer-003 |

## Skills
| id | keywords / signature | one-line | fetch |
|---|---|---|---|
| S-001 | mutants, break a rule, prove tests, gap | Prove a test suite by breaking rules | graph/skills/tests-and-merges.md § S-001 |
| S-002 | merge, dev, review, pull request, no-ff | Merge a finished task into dev | graph/skills/tests-and-merges.md § S-002 |
| S-003 | scrub, redact, log, secret, leak | Search free text for secrets | graph/skills/tests-and-merges.md § S-003 |

## Knowledge
| id | keywords / signature | one-line | fetch |
|---|---|---|---|
| K-example-001 | example, template, format | EXAMPLE: a fact with its source and date | graph/knowledge/example-fact.md § K-example-001 |
| K-brief-1 | barpraza, blueprint, port, rust, mysql, monolith | The blueprint is the research brief of its 341 tasks | graph/knowledge/briefs.md § K-brief-1 |
| K-brief-2 | CI, github, rust, workflow, gitleaks, coverage | CI core of a Rust workspace on GitHub | graph/knowledge/briefs.md § K-brief-2 |
| K-tool-001 | merge, pull request, email, noreply | GitHub's own merge writes the account's email into the commit | graph/knowledge/tool.md § K-tool-001 |
| K-tool-002 | coverage, docker, rustup, UnknownIssuer, proxy | The coverage image needs the proxy's CA | graph/knowledge/tool.md § K-tool-002 |
| K-tool-003 | report, send_message, refused, @parent, wake, timer | A worker session cannot send its report to the Coordinator; use a timer | graph/knowledge/tool.md § K-tool-003 |
| K-tool-004 | rustup, toolchain, download, cargo --version, offline, install | Any call of cargo lets rustup download the pinned toolchain | graph/knowledge/tool.md § K-tool-004 |
| K-tool-005 | pull request, credit line, Generated by, footer, app | The cloud environment adds a credit line to every pull request text | graph/knowledge/tool.md § K-tool-005 |
| K-tool-006 | mount, tmpfs, missing folder, root, gitkeep, compose run --volume | A mount over a missing folder leaves a folder of root on the host | graph/knowledge/tool.md § K-tool-006 |
| K-tool-007 | mysqladmin ping, health check, wrong password | `mysqladmin ping` ends with 0 even with a wrong password | graph/knowledge/tool.md § K-tool-007 |
| K-tool-008 | cargo-registry, volume, user number, permission denied | A volume of cargo that one user filled is closed to another | graph/knowledge/tool.md § K-tool-008 |
| K-tool-009 | make, exit code, 2, script ends with 1 | make turns every failing script into the exit code 2 | graph/knowledge/tool.md § K-tool-009 |
| K-tool-010 | git add, gitkeep, ignored folder, ls-files, tmpfs | `git add -A` leaves out a file in an ignored folder without a word | graph/knowledge/tool.md § K-tool-010 |
| K-tool-011 | for loop, sh -c, exit code, set -e, compose command | A `for` loop in `sh -c` returns only the result of its last round | graph/knowledge/tool.md § K-tool-011 |
| K-tool-012 | GIT_DIR, GIT_INDEX_FILE, git -C, hook, clone | With `GIT_DIR` set, `git -C <copy>` works on the other repository | graph/knowledge/tool.md § K-tool-012 |
| K-tool-013 | core.hooksPath, init.templateDir, pre-merge-commit, git clone, git merge, conflict | Hooks of the caller run in every clone | graph/knowledge/tool.md § K-tool-013 |
| K-tool-014 | mktemp, TMPDIR, relative path, cd, clean-up | `mktemp -d` gives a relative path when TMPDIR is relative | graph/knowledge/tool.md § K-tool-014 |
| K-tool-015 | env --unset, ENV of an image, variable, one command, /proc/environ | A variable of an image reaches every command; `env` takes it away for one | graph/knowledge/tool.md § K-tool-015 |
| K-barpraza-001 | barpraza, every task, standing rule, Cargo.toml, mod line, threads, Debug, secret, E0432, E0433 | Standing rules for every task | graph/knowledge/barpraza.md § K-barpraza-001 |
| K-barpraza-002 | barpraza, kernel, config, errors, logging, workers, request id, T002, T003, T004, T005, T006, T007, T009 | Corrections of the kernel tasks T002 to T009 | graph/knowledge/barpraza.md § K-barpraza-002 |
| K-barpraza-003 | barpraza, contracts, openapi, asyncapi, events, saphyr, T010, T011, T012, T017 | Corrections of the contract tasks T010 to T018 | graph/knowledge/barpraza.md § K-barpraza-003 |
| K-barpraza-004 | barpraza, mysql, compose, secrets, sqlx, T019, T020, T029, T030, T034, T308 | Corrections of the database and container tasks T019 to T036 | graph/knowledge/barpraza.md § K-barpraza-004 |
| K-barpraza-005 | barpraza, CI, Makefile, coverage, T037, T038 | Corrections of the CI and Makefile tasks T037 and T038 | graph/knowledge/barpraza.md § K-barpraza-005 |
| K-ci-001 | CI, required check, skipped, always, needs, branch protection | A skipped required job counts as passed on GitHub | graph/knowledge/ci.md § K-ci-001 |
| K-ci-002 | gitleaks, leak scan, 0 commits scanned, merge commit | gitleaks can be green after scanning nothing | graph/knowledge/ci.md § K-ci-002 |
| K-ci-004 | uid, 1001, Permission denied, docker, volume | The number of the user decides about target/ and the registry | graph/knowledge/ci.md § K-ci-004 |
| K-ci-006 | ignored, cargo audit, deny warnings, exit 0 | cargo test ends with 0 when a test is ignored, cargo audit when a warning is found | graph/knowledge/ci.md § K-ci-006 |
| K-ci-007 | gitleaks, allow, gitattributes, redact, bypass | A leak scan can be switched off inside the same pull request | graph/knowledge/ci.md § K-ci-007 |
| K-ci-012 | one job, needs, required check, simple | One job is simpler and safer than several with a guard job | graph/knowledge/ci.md § K-ci-012 |
| K-ci-013 | guard files, reviewer, workflow changed, bypass | A pull request can rewrite its own guards | graph/knowledge/ci.md § K-ci-013 |
| K-ci-014 | gitleaks, merge, false alarm, remerge-diff, ignore | -m repeats a false alarm of gitleaks under each merge id | graph/knowledge/ci.md § K-ci-014 |
| K-ci-022 | gitleaks, git error, exit 0 | gitleaks ends with 0 after a git error | graph/knowledge/ci.md § K-ci-022 |
| K-ci-024 | planted key, gitleaks, history, test | A planted key written whole in a test turns the leak scan red for good | graph/knowledge/ci.md § K-ci-024 |
| K-ci-029 | gitleaks, default allowlist, svg, pdf | The default rules of gitleaks skip some paths | graph/knowledge/ci.md § K-ci-029 |
| K-ci-032 | GITHUB_STEP_SUMMARY, docker compose run, env, volume | A script in a container cannot write the summary of GitHub by itself | graph/knowledge/ci.md § K-ci-032 |
| K-ci-035 | first-parent, gitleaks, log-opts, max-count, narrow | --first-parent hides every commit of a pull request from the leak scan | graph/knowledge/ci.md § K-ci-035 |
| K-ci-038 | grep -q, pipefail, SIGPIPE, long output, printf | printf into grep -q loses a hit in a long output under pipefail | graph/knowledge/ci.md § K-ci-038 |
| K-ci-040 | gitleaks, commit message, verbose, file name | gitleaks reads no commit messages, and --verbose prints names of files raw | graph/knowledge/ci.md § K-ci-040 |
| K-ci-043 | clippy, manifest warning, unused dependency | clippy -D warnings does not cover the manifest warnings of cargo | graph/knowledge/ci.md § K-ci-043 |
| K-ci-044 | proxy, docker, relay, 172.17.0.1 | Containers reach a proxy on localhost through a relay on 172.17.0.1 | graph/knowledge/ci.md § K-ci-044 |
| K-ci-045 | mod line, test file, not compiled, green, tests folder | A test file that no mod line names never runs | graph/knowledge/ci-scripts.md § K-ci-045 |
| K-ci-047 | coverage, trait, ports, TOTAL 0, false red | llvm-cov ends with 1 on a crate that holds only traits | graph/knowledge/ci-scripts.md § K-ci-047 |
| K-ci-048 | mod line, tokio::test, link, symlink, mode 120000, pathspec | A search for `test]` misses tests, and git names a link only by its mode | graph/knowledge/ci-scripts.md § K-ci-048 |
| K-ci-057 | cargo-ok, File exists, os error 17, parallel containers, cargo-registry | Two containers that fill the empty cargo registry clash | graph/knowledge/ci-scripts.md § K-ci-057 |
| K-ci-058 | docker does not answer, restart, uptime, dockerd, daemon | The cloud machine restarts by itself, and Docker does not come back | graph/knowledge/ci.md § K-ci-058 |
| K-ci-062 | GitHub order, ##[, error, printed name | GitHub obeys `##[command]` anywhere in a line | graph/knowledge/ci-scripts.md § K-ci-062 |
| K-ci-068 | change a CI script, workflow, force push, .mailmap, GNUmakefile, python3 -m, rust-toolchain, diff-tree, renames, bypass, RUSTFLAGS, MAKEFLAGS, SHELLOPTS, GITHUB_ENV, build.rs, llvm-cov | Thirty small traps of the CI core are already held by its tests | graph/knowledge/ci-scripts.md § K-ci-068 |
| K-ci-072 | make ci, local CI, whole CI, docker, proxy, worker machine, CI_DOCKERFILE | `make ci` of barpraza-server: how to run it, and what it does not do | graph/knowledge/ci-scripts.md § K-ci-072 |
| K-ci-073 | gitleaks, fingerprint, .gitleaksignore, shallow clone, depth | A fingerprint from a shallow clone names the wrong commit | graph/knowledge/ci-scripts.md § K-ci-073 |
| K-ci-074 | prettier, npx, prettierrc, node_modules, foreign code, ENOTEMPTY, list paragraph | Prettier by npx runs code of the branch, and prints source lines | graph/knowledge/ci-scripts.md § K-ci-074 |
| K-ci-075 | wait -n, xargs, 255, 127, background, parallel, exit code | Shell jobs at the same time: `wait -n -p` loses one, xargs stops at 255 | graph/knowledge/ci-scripts.md § K-ci-075 |
| K-rust-001 | Debug, escape, newline, scrub, secret | A Debug text writes a line end as two signs | graph/knowledge/rust.md § K-rust-001 |
| K-rust-002 | axum, middleware, cancelled, panic, drop, log line | A request that is cancelled or panics leaves middleware early | graph/knowledge/rust.md § K-rust-002 |
| K-rust-003 | panic, stderr, hook, catch_unwind | catch_unwind does not silence the panic text | graph/knowledge/rust.md § K-rust-003 |
| K-rust-004 | yaml, anchor, RUSTSEC-2024-0449, saphyr | serde_yaml_ng has no repeated anchors and an advisory | graph/knowledge/rust.md § K-rust-004 |
| K-rust-005 | sqlx, mysql, login refused, tls | sqlx needs tls-rustls for a fresh MySQL 8.4 | graph/knowledge/rust.md § K-rust-005 |
| K-rust-006 | serde_json, error text, secret, leak | The error text of serde_json can show the value that it refused | graph/knowledge/rust.md § K-rust-006 |
| K-rust-007 | symlink, fs::write, set_permissions, create_new, secret | `fs::write` and `set_permissions` follow a link, `create_new` does not | graph/knowledge/rust.md § K-rust-007 |
| K-rust-008 | tracing, ?field, plain field, quotes, scrub, line break, JSON, password | The quotes of `?text` protect a secret in a log line: do not remove them for looks | graph/knowledge/rust.md § K-rust-008 |
| K-rust-009 | tokio, supervisor, guarded, panic hook, task_local, abort, JoinHandle, stop, watch, worker | A supervisor on tokio: six traps | graph/knowledge/rust.md § K-rust-009 |
| K-rust-010 | tracing, set_default, multi_thread, test log, paused clock | Catch the log of a tokio runtime with many threads in a test | graph/knowledge/rust.md § K-rust-010 |
| K-rust-011 | sqlx, mysql, pool, begin, cancel, dropped, after_release, transaction, sql_mode, ring | sqlx 0.9.1 with MySQL: a dropped caller dirties the pool, and five smaller traps | graph/knowledge/rust.md § K-rust-011 |
| K-rust-012 | mysql, deadlock, 1213, 1064, 1411, GET_LOCK, migration, ledger, CREATE right | MySQL 8.4: what its errors and locks really do | graph/knowledge/rust.md § K-rust-012 |
| K-rust-013 | mysql 1038, sort_buffer_size, ORDER BY, JSON, TEXT, outbox, statistics | ORDER BY with a JSON or TEXT column fails as soon as one value is over 256 KB | graph/knowledge/rust.md § K-rust-013 |
| K-rust-014 | image, picture, photo, memory, Lanczos3, WebP, JPEG, progressive, iCCP, VmHWM | The memory of a picture: `image` 0.25 and its decoders count only a part of it | graph/knowledge/rust.md § K-rust-014 |
| K-rust-015 | axum, Allow, 405, MatchedPath, opentelemetry, otlp, traceparent, panic, spawn_blocking | axum 0.8 and OpenTelemetry 0.33 behind one router | graph/knowledge/rust.md § K-rust-015 |
| K-rust-016 | timeout, rollback, hang, statement, limit, transaction | A `timeout` inside a sqlx transaction does not end a running statement | graph/knowledge/rust.md § K-rust-016 |
| K-rust-017 | queue, worker, poll, spin, MIN, next_attempt_at, statements per second | A queue worker that sleeps until the next due row can spin | graph/knowledge/rust.md § K-rust-017 |
| K-rust-018 | MEMBER OF, JSON, list of ids, IN, erasure | Compare an id inside a JSON column with a list of ids | graph/knowledge/rust.md § K-rust-018 |
| K-rust-019 | proxy, silent, mute, timeout, pool timed out, limit | A proxy that goes silent tests the limit of the pool, not the one of a step | graph/knowledge/rust.md § K-rust-019 |
| K-rust-020 | lock, timeout, dropped, second try, inbox, SLEEP, innodb_lock_wait_timeout | A dropped transaction keeps its locks while MySQL runs its statement | graph/knowledge/rust.md § K-rust-020 |
| K-test-001 | false green, table test, overlap, mutant | A test is green because another rule hides the fault | graph/knowledge/testing.md § K-test-001 |
| K-test-002 | type, number, list, null, false green | A secret is not always a text | graph/knowledge/testing.md § K-test-002 |
| K-test-003 | contains, exact, assertion, weakened | contains(..) hides noise and doubled output | graph/knowledge/testing.md § K-test-003 |
| K-test-004 | time, flaky, performance test, growth | A test of time needs two lengths, not a clock | graph/knowledge/testing.md § K-test-004 |
| K-test-005 | fixture, trace id, constant, mutant | One fixed value proves little | graph/knowledge/testing.md § K-test-005 |
| K-test-006 | copied target, CARGO_MANIFEST_DIR, mutant, baseline | A copied target/ tests the old folder | graph/knowledge/testing.md § K-test-006 |
| K-test-007 | recorded call, stand-in, cut off, options | A test that shortens a call before it compares hides what it cut off | graph/knowledge/testing.md § K-test-007 |
| K-test-008 | stand-in, failing call, not called, git | A stand-in that fails every call of a word hides the unguarded one | graph/knowledge/testing.md § K-test-008 |
| K-test-009 | source text, comment, contains, script | A search in the source text of a script is satisfied by a comment | graph/knowledge/testing.md § K-test-009 |
| K-test-010 | allowlist, denylist, forbidden, mutant, options | A list of forbidden things always lacks one | graph/knowledge/testing.md § K-test-010 |
| K-test-011 | set, equal entries, same message, compare | A comparison of sets hides two equal entries | graph/knowledge/testing.md § K-test-011 |
| K-test-012 | environment, GITHUB_STEP_SUMMARY, real state | Plant each fault in the state of the real place too | graph/knowledge/testing.md § K-test-012 |
| K-test-013 | exit code, 137, killed, missing tool, retry, stand-in | A stand-in that knows one exit code hides a script that knows only that one | graph/knowledge/testing.md § K-test-013 |
| K-test-014 | first call, stops early, later calls | A run that stops at its first call proves nothing about the later ones | graph/knowledge/testing.md § K-test-014 |
| K-test-015 | env clear, GITHUB_ACTIONS, CI, switch | A test that clears the environment never sees a switch on CI or GITHUB_ACTIONS | graph/knowledge/testing.md § K-test-015 |
| K-test-016 | unknown entries, retain, extra step | A list that skips unknown entries lets the entry in that hides the fault | graph/knowledge/testing.md § K-test-016 |
| K-test-017 | range, max-count, limit, long | A range that only grows needs a planted one longer than any round limit | graph/knowledge/testing.md § K-test-017 |
| K-test-018 | broken bytes, commit message, i18n.commitEncoding | git repairs broken bytes of a commit message by itself | graph/knowledge/testing.md § K-test-018 |
| K-test-019 | retry, stand-in, once | A planted fault that is used up after one use also catches every retry | graph/knowledge/testing.md § K-test-019 |
| K-test-020 | exit code, bad output, table test, find -L, mutant | A table of bad outputs with one exit code proves only the exit code | graph/knowledge/testing.md § K-test-020 |
| K-test-021 | last, first, loop, state, reset, entry before | A rule about the last one needs one before and one behind | graph/knowledge/testing.md § K-test-021 |
| K-test-022 | left out, not called, stand-in, calls, hidden output | "Left out" is proven by the calls, not by the text | graph/knowledge/testing.md § K-test-022 |
| K-test-023 | libtest, printed line, planted output, nocapture, line end | A line that a test prints itself needs a line end before it | graph/knowledge/testing.md § K-test-023 |
| K-test-024 | file unchanged, marker, same content, written again | A marker text shows that a file was not written again | graph/knowledge/testing.md § K-test-024 |
| K-test-025 | stand-in, recorded calls, files, health check, or true | A stand-in that records calls does not see what the script does to files | graph/knowledge/testing.md § K-test-025 |
| K-test-026 | env_clear, LLVM_PROFILE_FILE, profraw, coverage red | A test that starts our program without any variable is red under llvm-cov | graph/knowledge/testing.md § K-test-026 |
| K-test-027 | current_exe, child process, test name, round trip, serialize, enum, sample, contract | A test that starts itself again must prove that the child saw the same data | graph/knowledge/testing.md § K-test-027 |
| K-test-028 | helper, filter_map, fallback, null in enum, list or object, port of tests, contracts, CONTRACTS_DIR | A test helper that reads a document stops at a wrong kind of value | graph/knowledge/testing.md § K-test-028 |
| K-test-029 | dropped future, cancel, poll, waker, SIGNAL, trigger | A dropped future is tested at every place where it waits | graph/knowledge/testing.md § K-test-029 |
| K-test-030 | proxy, COMMIT, GET_LOCK, trigger, outage, TLS, planted faults, attempts | Cut a connection at an exact place without a sleep | graph/knowledge/testing.md § K-test-030 |
| K-test-031 | test database, pool, Drop, lock_wait_timeout, trigger, hang | The pool of a test outlives the test | graph/knowledge/testing.md § K-test-031 |
| K-test-032 | limit, body stream, memory, noise, pause, rule without a test | A limit is proven by what was taken, not by the answer | graph/knowledge/testing.md § K-test-032 |
| K-test-033 | CARGO_TARGET_DIR, copy, clone, stale, false green, asyncapi.yaml | Two copies of a workspace with one target folder give false results | graph/knowledge/testing.md § K-test-033 |

## Decisions
| id | keywords / signature | one-line | fetch |
|---|---|---|---|
| D-001 | example, decision, format | EXAMPLE: one decision with its reason | graph/decisions.md § D-001 |
| D-002 | barpraza, pipeline, attackers, auditors | Full pipeline for every barpraza task | graph/decisions.md § D-002 |
| D-003 | barpraza, research, brief, confirm attack | The blueprint is the research; 2 confirm attackers per task | graph/decisions.md § D-003 |
| D-004 | session, reuse, archive, new round | Every order gets a new session; a finished one is closed at once | graph/decisions.md § D-004 |
| D-005 | CI, checks, workflow, merge, pull request | CI is mandatory; no merge past a red or missing check | graph/decisions.md § D-005 |
| D-006 | next task, order, merge, parked, repair | The next task starts only after the current one passed CI and is merged | graph/decisions.md § D-006 |
| D-007 | spec, task sheet, confirm attack, research | Correct a faulty sheet and attack again until clean | graph/decisions.md § D-007 |
| D-008 | gate, graph, enforce, pipeline, Graph line | Gates and graph entries are enforced at every step | graph/decisions.md § D-008 |
| D-009 | script, inference, self-improvement, tool, automate | Scripts in place of inference, proven by an independent attack | graph/decisions.md § D-009 |
| D-010 | Prettier, format, harness CI, workflow | CI also for the harness, and Prettier for everything that is not Rust | graph/decisions.md § D-010 |
| D-011 | unit, integration, smoke, e2e, steps, CI | CI shows the four kinds of tests as steps of their own | graph/decisions.md § D-011 |
| D-012 | rounds, attackers, limit, two | Two attackers, two rounds, no more | graph/decisions.md § D-012 |
| D-013 | coverage, minimum, 75, 80, 95, limit | Coverage: 75 % is the floor, 80 % the aim | graph/decisions.md § D-013 |
| D-014 | local CI, make ci, act, before pull request, docker | The CI is green on the own machine before a pull request opens | graph/decisions.md § D-014 |
| D-015 | merge, green, pull request, at once | A green pull request is merged at once | graph/decisions.md § D-015 |
| D-016 | role, devops-engineer, roster, 20 minutes, time limit, stop, progress | The right agent for each step; no agent longer than 20 minutes without a result | graph/decisions.md § D-016 |
| D-017 | pull request, open, edit, credit line, read back | The Coordinator opens the pull request and edits the credit line out of it | graph/decisions.md § D-017 |
| D-018 | merged code, attack, audit, after the merge, late check | No check on merged code | graph/decisions.md § D-018 |
| D-019 | pull request, who opens, Owner, wait, credit line | The Coordinator opens every pull request, the Owner is not asked | graph/decisions.md § D-019 |
| D-020 | branches, clean up, dev, main, delete, 403 | Only dev and main are long-term branches | graph/decisions.md § D-020 |
| D-021 | batch, group, one run, one pull request, several plan tasks, speed | Plan tasks of one shape go through the pipeline in one run | graph/decisions.md § D-021 |
| D-022 | merge, squash, verified, unverified, signature, badge, email | GitHub merges each pull request into dev as one commit, so it is Verified | graph/decisions.md § D-022 |
