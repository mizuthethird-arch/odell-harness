# Role graph: auditor

## R-auditor-001 — Compare with the version before, not only with the original
- Hit: 2026-12-31 · By: pipeline of barpraza-server
- Situation: T003: a fix let a secret out again that the build before had hidden.
- Lesson: keep your inputs of the last round in the report and run them against old, new and original.

## R-auditor-002 — Read the log of a planted red before you count it
- Hit: 2027-01-01 · By: auditor 1 of t-911
- Situation: a planted fault was red after 2 seconds because two containers clashed, not only because of the fault.
- Lesson: a red counts only when its own message stands in the log.

## R-auditor-003 — A copied target/ keeps the old path of the repository in the test program
- Hit: 2027-01-01 · By: auditor 2 of t-916
- Situation: 15 breaks in files that a test reads at run time looked unnoticed; the program read the old folder.
- Lesson: force a new build in each copy, and see one known break turn red before you believe a green one.

## R-auditor-004 — Break the nested case and swap the two handles too
- Hit: 2027-01-01 · By: both auditors of t-919
- Situation: a test that blocks in the round said nothing about work that blocks inside `guarded`; and after one task became two, an `abort()` on the wrong one stayed green.
- Lesson: plant each fault in the inner case as well, and when a repair splits something in two, swap the two parts as a fault.
- Lesson 2: a planted fault that hangs goes on after the time limit of `cargo test`: the test program is a child of cargo. One of them grew to 6.8 GB in 25 minutes. Run the program itself with `timeout`, and look with `ps` at the end.

## R-auditor-005 — A planted fault hits the first place of a text that stands twice
- Hit: 2027-01-01 · By: the auditor of t-924
- Situation: two faults for a new operation of a YAML file landed in an old one. The hash test of the old parts turned red and looked like the proof.
- Lesson: plant only in a text that stands once, or in the last match, and read which test failed. Count red and green from the log with a script, never by hand.

## R-auditor-006 — A copied target/ holds several builds of a test program, and a child prints "ok" into a red log
- Hit: 2027-01-01 · By: the auditor of t-927
- Situation: the first round of faults ran old programs, and only the run without a fault showed it. Later a child's `test result: ok` made a red look green.
- Lesson: take the program from the `Executable` lines of cargo, and count red by the exit code. A limit is tested at the largest size that is still accepted: a row above it is refused and proves nothing. When a sum has two parts, the largest accepted pair is another size than the largest single one: work it out from the formula and measure it at the highest quality too.

## R-auditor-007 — Parallel runs with different faults need names and a MySQL of their own
- Hit: 2027-01-02 · By: the auditor of t-928
- Situation: a test database has a fixed name for each path, so parallel runs of one program destroyed each other, and 20 runs filled a table of the shared server.
- Lesson: put the number of the fault into the name of the folder or the database, and start a MySQL container of your own for many runs. Remove it at the end.

## R-auditor-008 — Put a case without a fault into every table of planted faults
- Hit: 2027-01-02 · By: the auditor of t-930
- Situation: 168 red cases in 20 seconds, and the script had never started, because of a relative path.
- Lesson: a control that must be green, and the message beside each exit code. For a file that a test reads at run time: `unshare -m` and `mount --bind <fault> <file>` run many faults at the same time with one built program.

## R-auditor-009 — Ask a cache with the OLD key first, and compile what a comment tells the reader to do
- Hit: 2027-01-02 · By: two auditors of t-929
- Situation: "a failed read makes the old keys fresh again" stayed green, because the row asked with the new key first and so started a read. "Give it to `Auth`" stood in a comment and did not compile.
- Lesson: plant "a failed refresh counts as a good one" for every cache. Build the one line that a comment asks for.

## R-auditor-010 — Ask each "once" and "never" where it is remembered
- Hit: 2027-01-02 · By: the second audit of t-931
- Situation: a text promised "once for each date", and the dates stood in the memory of one job. Two servers, or a restart with the clock a minute back, ran it again.
- Lesson: for each promise try a second server and a restart. To see that a repair changed comments only, compare both heads without comments by a script.
