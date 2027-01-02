# Skills: tests and merges

## S-001 — Prove a test suite by breaking rules
- Use when: a suite is written, before it is called done
- Steps:
  1. Make a throwaway copy of the code.
  2. Break one rule at a time: turn a branch, drop a list entry, move a limit.
  3. Run the suite. Green means a gap: add a row that only this rule covers.
  4. See each new test red once.
- Traps:
  - another rule catches the break (K-test-001); numbers and lists are forgotten (K-test-002)
  - a copied `target/` holds test programs with the old folder built in, so every break looks red: leave `target/` out and see a green baseline first (R-auditor-003)
  - to run many breaks at once without a new build, mount each copy over the built-in folder with `unshare -m` (five at once: 139 breaks in 16 minutes on 4 cores)
- Pass check: every rule that matters turns at least one test red; the rest is named with its reason
- Verified: 2026-12-31 · Source: T003, 167 rules broken, 44 unnoticed at first, 41 of them closed

## S-002 — Merge a finished task into dev
- Use when: audit and security are clean and the pull request is green
- Steps:
  1. The reviewer makes the `--no-ff` merge commit on the newest `dev`, with the noreply address as author and committer.
  2. All tests on the merged state, with default threads and with one.
  3. Exactly this commit goes to `dev`; GitHub marks the pull request as merged and deletes the branch.
  4. Tick the atoms, close the issue, sync the page, write the graph, close the sessions.
- Traps:
  - the merge button writes the private address of the account (K-tool-001)
  - Cargo.toml and Cargo.lock conflict between tasks: both sides stay
- Pass check: `git log -1` shows two parents and the noreply address; the pull request shows as merged
- Verified: 2026-12-31 · Source: T010 and T019

## S-003 — Search free text for secrets
- Use when: text of others reaches a log
- Steps:
  1. Keep secrets out first: fields by name, no Debug on types that hold one.
  2. Rules by name and value; look at decoded and escaped forms too.
  3. Attack each new rule before it is built, against the older version and the original.
- Traps:
  - a line end between name and value: the next line's name is taken for the value
  - a scheme word such as Bearer is taken for the value and the secret stays
  - hiding too much makes faults impossible to find
  - reading more names can uncover another secret, because the scan jumps past a value it hides: search the end of a hidden value for further signs
- Pass check: nothing leaks that an earlier version held back; the time grows with the length
- Verified: 2026-12-31 · Source: three audits of T003
