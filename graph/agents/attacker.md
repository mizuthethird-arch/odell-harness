# Role graph: attacker

## R-attacker-001 — Look for the day one
- Hit: 2026-12-31 · By: pipeline of barpraza-server
- Situation: T037: the planned CI would have been red at once, without a fault.
- Lesson: run the planned commands on the state of today before you attack the idea.

## R-attacker-002 — Walk through the sheet as two strangers
- Hit: 2026-12-31 · By: pipeline of barpraza-server
- Situation: t-037 looked complete after two attacks; a walk as tester and as builder found six guesses about names, places and exit codes.
- Lesson: read a sheet once as the tester and once as the builder, and stop at every guess. A sheet needs an interface.

## R-attacker-003 — Ask what starts the check
- Hit: 2026-12-31 · By: pipeline of barpraza-server
- Situation: a list of forbidden files was checked by a word of make, and one of those files replaced make's own words. Four attackers had read past it.
- Lesson: for each guard, follow the way back to what starts it, and attack that first.

## R-attacker-004 — Ask at which step foreign code runs first
- Hit: 2026-12-31 · By: pipeline of barpraza-server
- Situation: a build script of a pull request could rewrite the checks that came after it.
- Lesson: trust nothing after the first foreign code; the checks that need no foreign code go before it.

## R-attacker-005 — Hold each comment of a test against its assertions
- Hit: 2026-12-31 · By: pipeline of barpraza-server
- Situation: t-037, two comments promised checks that no assertion made; mutants stayed green.
- Lesson: read what a test's name and comment promise, then look for the line that checks it.

## R-attacker-006 — Run the wrong solution the way the real place runs it
- Hit: 2026-12-31 · By: pipeline of barpraza-server
- Situation: t-037, the blocker showed only when all steps ran with GitHub's own variables and failing tools.
- Lesson: start the whole chain once as the real place does, with every tool failing, and count what is still green.

## R-attacker-007 — Test each rule about a commit once on a merge
- Hit: 2027-01-01 · By: attacker of the tests of t-911
- Situation: all planted links stood in plain commits; two wrong solutions that see nothing in a merge stayed green.
- Lesson: a pull request on GitHub is a merge, so plant each fault there too. A tool that breaks rules must fail when no test ran: a wrong path showed 30 false greens.

## R-attacker-008 — For each "starts with" rule, plant a valid start with the searched words behind it
- Hit: 2027-01-01 · By: second attacker of the tests of t-911
- Situation: `pub mod other; // mod vat;` was taken for `mod vat;` and no test noticed.
- Lesson: comment lines alone do not prove the rule; the words must also stand behind another good start.

## R-attacker-009 — Hold the cases that were decided after the tests against the tests
- Hit: 2027-01-01 · By: attacker of t-919
- Situation: the sheet got five decided cases after the tests were written. Four had no test, and a wrong solution passed in each of the four.
- Lesson: read the last part of the sheet first and look for the row of each line.

## R-attacker-010 — Put the wrong solutions behind one environment variable in one build
- Hit: 2027-01-02 · By: the attacker of t-928
- Situation: six wrong workers against five test programs took 71 s, and four of them were green everywhere.
- Lesson: write the solution that the sheet allows, then the ones a hurried builder would write. A green one is a missing row.

## R-attacker-011 — Hold each "nobody" and "always" of a decision against the plan's list of all kinds
- Hit: 2027-01-02 · By: the attacker of t-929
- Situation: "a token without a session lets nobody in" locked out the displays, which have a device and no session. A PIN proof always has one, and a row let it pass without.
- Lesson: read the facts of all kinds of the thing, not only of the two in the task.

## R-attacker-012 — Write the right solution yourself and run ALL old programs on it
- Hit: 2027-01-02 · By: two attackers of t-931
- Situation: the only blocker stood in an old test that counts all columns of a schema. Three more were signatures that could not be nested as the sheet promised.
- Lesson: compile the signatures of a sheet with the nesting that it wants. Before a migration, search the old tests for `information_schema`. Put the wrong solutions behind one environment variable in one build.
