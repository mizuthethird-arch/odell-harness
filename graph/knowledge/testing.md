# Knowledge: tests

## K-test-001 — A test is green because another rule hides the fault
- Status: PROVEN
- Verified: 2026-12-31 · Source: attacker 2 of T003
- Detail: `Pin_Code` was hidden by `pin`, not by `code`. Give each rule a row that no other rule covers.

## K-test-002 — A secret is not always a text
- Status: PROVEN
- Verified: 2026-12-31 · Source: attacker 2 of T003
- Detail: a number, a list or null under a secret name needs its own row; a mutant that kept numbers stayed green.

## K-test-003 — contains(..) hides noise and doubled output
- Status: PROVEN
- Verified: 2026-12-31 · Source: attacker 1 of T003
- Detail: compare the whole field where the original compares the whole field.

## K-test-004 — A test of time needs two lengths, not a clock
- Status: PROVEN
- Verified: 2026-12-31 · Source: T003, held under load
- Detail: compare the growth of the time with the growth of the input, best of several runs, generous factor.

## K-test-005 — One fixed value proves little
- Status: PROVEN
- Verified: 2026-12-31 · Source: attacker 1 of T003
- Detail: with one trace id a mutant that kept the first id for ever stayed green. Use two different ones in one test.

## K-test-006 — A copied target/ tests the old folder
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 1 of t-037
- Detail: `env!("CARGO_MANIFEST_DIR")` is built into the test program. Copies with `target/` all tested one folder, and every break looked red.

## K-test-007 — A test that shortens a call before it compares hides what it cut off
- Status: PROVEN
- Verified: 2026-12-31 · Source: test attacker 1 of t-037
- Detail: the options before the command were cut away and never checked. Compare the whole call, or name what was cut.

## K-test-008 — A stand-in that fails every call of a word hides the unguarded one
- Status: PROVEN
- Verified: 2026-12-31 · Source: test attacker 2 of t-037
- Detail: write down all calls of a good run, then let each single call fail by its number. "Was not called, so it passes" proves nothing.

## K-test-009 — A search in the source text of a script is satisfied by a comment
- Status: PROVEN
- Verified: 2026-12-31 · Source: test attacker 2 of t-037
- Detail: check what the script hands to the tool, not what stands in its text.

## K-test-010 — A list of forbidden things always lacks one
- Status: PROVEN
- Verified: 2026-12-31 · Source: test attacker 3 of t-037
- Detail: 53 of 114 mutants stayed green, most of them past a list of forbidden options or variables. Compare the whole call or name what is allowed.

## K-test-011 — A comparison of sets hides two equal entries
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 3 of t-037
- Detail: two commits with the same message became one, and a mutant with `--first-parent` stayed green. Put the id into each entry.

## K-test-012 — Plant each fault in the state of the real place too
- Status: PROVEN
- Verified: 2026-12-31 · Source: test attacker of round 2 of t-037
- Detail: GitHub always sets GITHUB_STEP_SUMMARY; the fault was planted only without it, and a mutant that was green only there survived.

## K-test-013 — A stand-in that knows one exit code hides a script that knows only that one
- Status: PROVEN
- Verified: 2026-12-31 · Source: test attacker of round 2 of t-037
- Detail: let the tool also be killed (137), be missing, end with 0 and an error text, and fail only at its first call.

## K-test-014 — A run that stops at its first call proves nothing about the later ones
- Status: PROVEN
- Verified: 2026-12-31 · Source: test attacker of round 2 of t-037
- Detail: check the later calls in a run that gets to the end.

## K-test-015 — A test that clears the environment never sees a switch on CI or GITHUB_ACTIONS
- Status: PROVEN
- Verified: 2026-12-31 · Source: second attacker of round 2 of t-037
- Detail: three lines in the Makefile turned 15 of 15 steps green on GitHub only. Set the variables of the real place in every planted run.

## K-test-016 — A list that skips unknown entries lets the entry in that hides the fault
- Status: PROVEN
- Verified: 2026-12-31 · Source: second attacker of round 2 of t-037
- Detail: an extra step `make fmt` before the format check repaired the format first. Refuse what the list does not know.

## K-test-017 — A range that only grows needs a planted one longer than any round limit
- Status: PROVEN
- Verified: 2026-12-31 · Source: second attacker of round 2 of t-037
- Detail: `--max-count=100` was green with 30 planted commits. Plant 150.

## K-test-018 — git repairs broken bytes of a commit message by itself
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 4 of t-037
- Detail: set `i18n.commitEncoding` to an unknown name to plant them; without it the mutant that skipped such messages stayed green.

## K-test-019 — A planted fault that is used up after one use also catches every retry
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 4 of t-037
- Detail: the stand-in fails at its first call and is good at the second; a script that tries again turns green and is found.

## K-test-020 — A table of bad outputs that all end with one exit code proves only the exit code
- Status: PROVEN
- Verified: 2027-01-01 · Source: auditor 2 of t-911
- Detail: the check of the output was removed and no test noticed, because each bad output came with exit 2. Plant each bad output with exit 0 too. In the same way a link to a file does not prove `find -L`; only a linked folder does.

## K-test-021 — A rule about the last one needs one before and one behind
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker of the tests of t-913
- Detail: `test result:` stood only before or only behind the row, so a solution that took the first one passed. In the same way a loop needs a good entry right before a broken one: a value kept from the entry before stayed unseen. And a flag that must stay set needs a good line behind the bad one: a script that cleared it stayed green (auditor 2 of t-913).

## K-test-022 — "Left out" is proven by the calls, not by the text
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker of the tests of t-913
- Detail: a search that ran and whose output was held back stayed green. Record the calls of the stand-in and look there.

## K-test-023 — A line that a test prints itself needs a line end before it
- Status: PROVEN
- Verified: 2027-01-01 · Source: auditor 1 of t-913, the first planted test proved nothing
- Detail: with one thread libtest writes `test <name> ... ` without a line end. So a planted `TOTAL` was never the first word of its line. Print `\n` first, and look at the output.

## K-test-024 — A marker text shows that a file was not written again
- Status: PROVEN
- Verified: 2027-01-01 · Source: test writer 2 of t-916, the wrong solution "SQL first" was noticed by 7 tests
- Detail: the program can write the same text again, so equal content proves nothing. Put a text of your own into the file before the run.

## K-test-025 — A stand-in that records calls does not see what the script itself does to files
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker of the tests of t-916, a script that opened or dropped the secrets stayed green
- Detail: plant files first, and compare content, modes and the list of files afterwards. In the same way a check of single words lets `|| true` through: compare the whole text.

## K-test-026 — A test that starts our program without any variable is red under cargo llvm-cov
- Status: PROVEN
- Verified: 2027-01-01 · Source: auditor 1 of t-916, the step Coverage was red every time
- Detail: `env_clear()` takes LLVM_PROFILE_FILE away too, so the program writes `default_*.profraw` into its own folder. Pass this one variable on. `cargo test` shows nothing of it: a test writer runs `cargo llvm-cov` once before the tests are frozen.

## K-test-027 — A test that starts itself again must prove that the child saw the same data
- Status: PROVEN
- Verified: 2027-01-01 · Source: reviewer, attacker and test writers of t-921 (T012)
- Detail: with a copied test name the child checked another table and both were green. The child prints what it checks, the parent compares. Three more blind spots of one day: a round trip that compares the raw value says nothing about the struct, so write the struct itself; one sample for each text lets a closed enum through, so send every allowed value; when the child reads an opened contract, expectations read from it are empty, so keep the real one beside it and let an unknown place panic.

## K-test-028 — A test helper that reads a document stops at a wrong kind of value
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker, writers C and D of t-923, 327 ported cases
- Detail: `filter_map(as_str)` hid a null in an enum in three cases, a fallback without `items` hid an object in place of a list in three. `value["key"] == null` is green when the key is gone: use `.get("key")`. A struct behind the schema hides a rule that the contract has lost: a refusal test asks who refused. Plant one wrong kind of value for each helper, it takes seconds with CONTRACTS_DIR. A check that holds for every table goes into the shared assertion and not into a test of its own, then no table forgets it.

## K-test-029 — A dropped future is tested at every place where it waits
- Status: PROVEN
- Verified: 2027-01-01 · Source: t-925, security and test writer, crates/kernel/tests/db/dropped.rs
- Detail: poll it n times by its waker, drop it, look at what the next caller gets, and count n up until it ends by itself. `tokio::time::timeout` is too coarse: it lost 0 rows where the drop by poll showed the fault each time. Open and warm everything first, so that n always means the same place. Once COMMIT is sent nobody knows the result: do not ask that the row is absent. `SIGNAL SQLSTATE 'HY000' SET MYSQL_ERRNO = n` gives any error of MySQL; a trigger with it on the ledger tests a failed write; a user without CREATE proves that code only reads.

## K-test-030 — Cut a connection at an exact place without a sleep
- Status: PROVEN
- Verified: 2027-01-01 · Source: t-926, crates/kernel/tests/relay_restart.rs
- Detail: a trigger with GET_LOCK holds the last statement; the test waits until MySQL shows `User lock`, tells its TCP proxy to drop the next bytes of the client, and frees the lock: the COMMIT is lost, also through TLS. A proxy that accepts and closes at once shows an outage in milliseconds; at a refused port sqlx tries for its whole 5 s. Count lost, double and out of order apart from each other. Where a counter grows with each failure, give a test a row with a very high count: a limit of 10 attempts stayed green. All planted faults stand in one build behind one variable: 32 faults in 4 minutes.

## K-test-031 — The pool of a test outlives the test
- Status: PROVEN
- Verified: 2027-01-01 · Source: t-926, crates/testkit/src/db.rs
- Detail: a task that nobody stopped writes into the next test through its clone of the pool: close the pool in the `Drop` of the database. A TRUNCATE waits up to a year for an open transaction: set `lock_wait_timeout`. INSERT triggers fire again when kept rows come back. Two tests that run one after the other need a limit in the lock and a clear text, or a fault shows as a hang.

## K-test-032 — A limit is proven by what was taken, not by the answer
- Status: PROVEN
- Verified: 2027-01-01 · Source: t-927, json_body.rs and pictures.rs of the kernel
- Detail: "read all, then compare" answered 413 as well: a body stream that counts what was taken shows it, and it ends by itself after 20 MB, else the wrong solution fills the memory. `tokio::time::pause()` tests a body that hangs for 30 s in milliseconds. Flat pictures do not see the encoder: 18 tests were green at 573 MB, noise shows it. Ask each builder for its rules that no test holds: 17 rows came out of it and two real faults.

## K-test-033 — Two copies of a workspace with one target folder give false results
- Status: PROVEN
- Verified: 2027-01-02 · Source: both test writers of t-928
- Detail: signature `cannot read <other clone>/crates/contracts/asyncapi.yaml`, or green tests over stubs. Cargo takes the crate of the other copy as fresh, and `env!("CARGO_MANIFEST_DIR")` keeps its path. Each copy has a target folder of its own; repair: `cargo clean -p <crate>` or touch the sources.
