# Archive: small traps of tests
K-test-006 lives on in R-auditor-003 and K-test-033. K-test-018 matters only for a change of the commit check of the CI. All others are about tests of shell scripts with stand-ins: read them before a change of scripts/make/ci/ or of its tests.

## K-test-006 — A copied target/ tests the old folder
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 1 of t-037
- Detail: `env!("CARGO_MANIFEST_DIR")` is built into the test program. Copies with `target/` all tested one folder, and every break looked red.

## K-test-018 — git repairs broken bytes of a commit message by itself
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 4 of t-037
- Detail: set `i18n.commitEncoding` to an unknown name to plant them; without it the mutant that skipped such messages stayed green.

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

## K-test-019 — A planted fault that is used up after one use also catches every retry
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 4 of t-037
- Detail: the stand-in fails at its first call and is good at the second; a script that tries again turns green and is found.

## K-test-022 — "Left out" is proven by the calls, not by the text
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker of the tests of t-913
- Detail: a search that ran and whose output was held back stayed green. Record the calls of the stand-in and look there.

## K-test-024 — A marker text shows that a file was not written again
- Status: PROVEN
- Verified: 2027-01-01 · Source: test writer 2 of t-916, the wrong solution "SQL first" was noticed by 7 tests
- Detail: the program can write the same text again, so equal content proves nothing. Put a text of your own into the file before the run.

## K-test-025 — A stand-in that records calls does not see what the script itself does to files
- Status: PROVEN
- Verified: 2027-01-01 · Source: attacker of the tests of t-916, a script that opened or dropped the secrets stayed green
- Detail: plant files first, and compare content, modes and the list of files afterwards. In the same way a check of single words lets `|| true` through: compare the whole text.
