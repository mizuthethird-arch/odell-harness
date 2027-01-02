# Role graph: test-writer

## R-test-writer-001 — A second writer finds what the first one cannot see
- Hit: 2026-12-31 · By: pipeline of barpraza-server
- Situation: T003: 44 of 167 broken rules had gone unnoticed by the first suite.
- Lesson: write down what a complete suite needs before opening the existing tests, then compare.

## R-test-writer-002 — Commit whole files early
- Hit: 2026-12-31 · By: pipeline of barpraza-server
- Situation: T012: finished tests lay unsaved in one container and nearly got lost.
- Lesson: commit and push each finished test file at once.

## R-test-writer-003 — Build a second correct solution in another style
- Hit: 2026-12-31 · By: pipeline of barpraza-server
- Situation: t-037, the first suite refused eight correct ways to build the same thing; only a second solution showed it.
- Lesson: after the suite is green with one solution, write another one in a different style. A test that is red there asks for a style, not for the spec.

## R-test-writer-004 — Set author and committer in the git config of the checkout
- Hit: 2027-01-01 · By: test writer 1 of t-911
- Situation: the names were set with export; the next shell had lost them, and a commit went out with the address of the container.
- Lesson: `git config user.name` and `user.email` in the checkout before the first commit, and read `%ae %ce` before each push. This holds for every role. No `#[path]`: a shared helper stands in `tests/<helper>/mod.rs` (K-ci-045).

## R-test-writer-005 — Keep the scripts of a planted run out of the planted commits
- Hit: 2027-01-01 · By: test writer 2 of t-911
- Situation: each run copies the real scripts into the planted repository; the next planted commit took them in, and the test was red for the wrong reason.
- Lesson: name them in `.git/info/exclude` of the planted repository, and read the message of each red test.

## R-test-writer-006 — A table test collects its faults and asserts once at the end
- Hit: 2027-01-01 · By: test writers of t-911, t-913 and t-916
- Situation: a table that stops at its first red row hides the rows behind it, so new rows were never seen red.
- Lesson: gather one line for each faulty row, and assert that the list is empty. 61 rows were seen red in one run.

## R-test-writer-007 — Let a stand-in fail one search at a time
- Hit: 2027-01-01 · By: test writer 1 of t-913
- Situation: a new check calls the same tool as an old one; a stand-in that fails every call lets the new check hide the old one.
- Lesson: tell the calls apart by their words, and give each its own test.

## R-test-writer-008 — A wrong solution is wrong in one point only
- Hit: 2027-01-01 · By: test writer 3 of t-913
- Situation: a planted fault broke a second rule too, and the test noticed it for that one.
- Lesson: read the message of the red test. It must name the rule that you broke.

## R-test-writer-010 — To change the library of a test, run the old and the new file on the same planted faults
- Hit: 2027-01-01 · By: test writer 1 of t-916
- Situation: 16 tests moved from one YAML reader to another.
- Lesson: compare which tests are red. 29 faults showed in one second that no check got lost.

## R-test-writer-011 — Run the tests once without the programs that the CI image lacks
- Hit: 2027-01-01 · By: test writer 2 of t-907
- Situation: a test started the program `kill`, which the image does not have; it would have been red on every run.
- Lesson: start the built test program with a PATH that leaves those programs out.

## R-test-writer-012 — Try the signature with a real body before you write many tests against the stub
- Hit: 2027-01-01 · By: test writer of t-925
- Situation: an async closure compiled with a stub that never awaited it, and failed in a spawned task. "Takes back all" was green for a fault that takes back one, because there was only one.
- Lesson: one throwaway solution first. "All" needs at least two.

## R-test-writer-013 — A limit that refuses needs a row on its good side too
- Hit: 2027-01-01 · By: the fourth test writer of t-927
- Situation: "None or under the limit" is also green for code that refuses everything, and a row far above the limit proves nothing.
- Lesson: name the largest size that must still pass, with its exact result, and the first one that is refused. And put the new check in front of the one that sees the fault by accident, so that the message names it.

## R-test-writer-014 — A full kernel run leaves databases and users behind, and a cut is not a lost answer
- Hit: 2027-01-02 · By: test writers of t-927 and t-928
- Situation: one run left 163 `test_*` databases, a red one two MySQL users. 2,100 long events took 11 s, because the logger reads the JSON text of an event for each line. A cut connection tested the COMMIT that MySQL never got.
- Lesson: list databases and users before the run and drop only the new ones. Put the large text on the span. For a COMMIT without an answer the proxy passes the question on and keeps every answer back.

## R-test-writer-015 — Four ways to see what a worker of a queue does
- Hit: 2027-01-02 · By: a test writer of t-928
- Situation: two planted faults were green at first: two events at once, and an ORDER BY over a payload. In a copy of the workspace the tests were green over stubs.
- Lesson: give the pool of a worker 4 connections, one hides two events at once. `ALTER INDEX … INVISIBLE` on the sort keys makes MySQL sort every time. A trigger that notes each counted try shows waits without a race. A copy of the workspace needs a target folder of its own.

## R-test-writer-016 — Several planted faults in one build, and the missing function first
- Hit: 2027-01-02 · By: a test writer of t-928
- Situation: 41 faults in 7 builds took 3 minutes. Two faults for one test hid each other.
- Lesson: in one build each fault belongs to another test; read each message. A test that first calls the function that is missing is red in milliseconds, one that waits for a worker takes 10 s.

## R-test-writer-018 — Run a new row several times with the repair, alone and beside the others
- Hit: 2027-01-02 · By: a test writer of t-928
- Situation: a row was red for the right reason, and with the repair red in 2 of 3 rounds: it took the lock of an older delivery for the new one.
- Lesson: red for the right reason says nothing about a flaky green. Three rounds with the trial repair before the commit.

## R-test-writer-019 — Prove "at most k at the same time" without a race
- Hit: 2027-01-02 · By: the test writer of t-930
- Situation: counting alone was green for a script that ran batches.
- Lesson: call n ends only after call n + k - 1 has started, and count those that run. It is red for one after the other, for batches and for one too many.

## R-test-writer-020 — Two small proofs: which database it was, and whether a printed time is true
- Hit: 2027-01-02 · By: a test writer of t-930
- Situation: a function drops its database again, and a script prints how long it took.
- Lesson: a migration that writes into a missing table gives MySQL 1146, which names the database. Hold a printed time against the time that the test measures itself, with slow work before it; a fixed upper limit is flaky.

## R-test-writer-021 — Let every step hang at once and hold the sum of the limits
- Hit: 2027-01-02 · By: a test writer of t-929
- Situation: "5 s for each pool" and "85 s in all" did not fit together; only the row with all steps hanging showed it.
- Lesson: one row for the sum. A test limit made with `tokio::time::timeout` runs on the paused clock too, so it must be larger than the sum. A door that closes before a wait needs a caller during the wait: one that comes later is refused anyway. Drop a caller on a sign from its work, not after a time. A route of a test answers with the values that it got: then the red message shows that a strange body came through.
