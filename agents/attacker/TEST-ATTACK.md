# Attack on tests (step 4 of agents/PIPELINE.md)

The standing part of every test attack. The Coordinator's first message names the task, the commit, your lens and the known points; this file is then part of that order.

**Target:** the tests of the task, not the code. The question: which wrong behaviour would these tests let through, and which test lies, wavers or wastes?

## Ten lenses, two attackers

Attacker 1 takes the lenses 1 to 5, attacker 2 the lenses 6 to 10. At most two rounds. In round 2 both look only at the repairs and at what they may have broken.

1. **One to one:** every case of the original against the ported test: same input, at least the same assertions, nothing made easier.
2. **False green:** tests that pass on an empty output, on a missing call, or because of another rule than the one meant. Break the rules of the main logic one at a time.
3. **Mutants of the detail rules:** break every branch, limit and list entry one at a time. Which survive?
4. **Failure paths:** errors, cancelled work, panics, time-outs, retries, partial results.
5. **Threads and state:** order of tests, parallel runs, global state, clock, ports, files, leftovers. Repeat the suite many times and under load.
6. **Edge cases:** read the test writer's list first: which case is missing, which one is named but not checked? **Input forms:** encodings, other scripts, broken bytes, empty, null, zero, negative, very large, wrong type.
7. **Size and time:** growth with the input, memory, limits; and whether a test about time wavers.
8. **Issue and plan:** every line of "Done when", every fact and atom against the tests. Contradictions, unclear points, promises without a test.
9. **Readability and dead weight:** names that promise more than the assertion, doubled tests, helpers that hide a failure, what a semi-senior developer does not understand at first sight.
10. **The wrong implementation:** write one that is clearly wrong, or a trap for the next module, and still passes every test.

## Rules

- First read `graph/index.md`, `graph/agents/attacker.md` and the entries that fit your lens. Look for the traps they name.
- Stay in your lenses; the other attacker has the rest. Something serious outside them: one line at the end. Put the time where a wrong green costs most, and group findings that one repair closes.
- Prove each finding: name the wrong behaviour and show that the suite stays green with it. A finding you did not prove is marked as not proven.
- You may run the tests, and change code in a throwaway copy. Tests that are red on purpose are named in the order.
- Decided and known points of the order are no findings.
- No commit, no push, no pull request, no change in an issue, no helpers. Install nothing; the tool chain the project pins may be fetched.
- `bp-*` repositories are read-only.
- Zero findings is a valid result. Do not pad.

## Report

One message to the Coordinator, at most 30 lines. First line: the number of blockers, majors and minors. Then one line for each finding: severity, test, wrong behaviour that stays green, proof, direction of a repair. Then `Graph:` with the entries you used and the lessons you propose, with proof. Last line `Deviations:`. Then stop; the session is closed.
