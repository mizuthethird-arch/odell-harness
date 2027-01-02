# Experience: reviewer

## R-reviewer-001 — Hold each "the rest" and each "all" of a pull request text against the list in the code
- Hit: 2027-01-01 · By: reviewer of t-924 and t-925
- Situation: "the rest 500" was false for a deadlock, which answers 503. In another text two limits were missing.
- Lesson: count every number again, read each list beside the code, and look for what is only described and not served yet.

## R-reviewer-002 — Search the tests for the text of the stubs after the build
- Hit: 2027-01-01 · By: reviewer of t-926
- Situation: `assert!(!cause.contains("not built"))` came with the stubs and stayed when they were gone. It could never fail, and the audit did not see it.
- Lesson: when the code is built, look for what the tests say about the stubs.

## R-reviewer-003 — Run a repair of timing beside a control with the old constant
- Hit: 2027-01-02 · By: the reviewer of t-928
- Situation: the longest wait was 12 s. Only the control with the old wait, 72 s for the same second, showed that the probe sees the fault.
- Lesson: the same program, the old constant, the same server, at the same time.

## R-reviewer-004 — When a script has two passes, hold each comment against both
- Hit: 2027-01-02 · By: the reviewer of t-930
- Situation: three false comments were true for the pass with one thread and not for the other.
- Lesson: read "each", "once" and "everything" for every pass alone.

## R-reviewer-005 — After a repair, look at the older neighbours and at the public text
- Hit: 2027-01-02 · By: the reviewer of t-929
- Situation: a repair added two helpers, and two older tests still did the same by hand. A section "different from the old services" named gaps of the old system in a public repository.
- Lesson: search the file for what a new helper replaces. Write a stricter rule as a plain rule, without a comparison.

## R-reviewer-006 — After a repair that changes a rule, read the old rows and the old files too
- Hit: 2027-01-02 · By: the reviewer of t-931
- Situation: a row stayed green under a comment that was false since the repair, and a file that the branch did not touch still said "belongs to T024".
- Lesson: read every row of the table that the rule touches, and search the whole repository for the numbers of the tasks that are merged.
