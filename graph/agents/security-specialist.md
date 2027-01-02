# Experience: security-specialist

## R-security-specialist-001 — Try a repair with the neighbours of the fault, not only with the fault
- Hit: 2027-01-01 · By: rounds 1 to 3 of t-907
- Situation: the check against a link at the file and its folder let a folder with a link inside through.
- Lesson: for a path try: link at the file, link at each folder above, a folder in its place, missing, a named pipe.

## R-security-specialist-002 — A test of a dropped future proves only the moment at which it drops
- Hit: 2027-01-01 · By: security of t-925
- Situation: two green tests dropped a transaction in its work. The fault sat in BEGIN and in the first prepare, where nobody had looked.
- Lesson: ask for each await. And after the repair of a pool, count the connections on the side of the server too: the pool showed 3, MySQL held 21.

## R-security-specialist-003 — Try a large value among many small ones, not alone
- Hit: 2027-01-01 · By: security of t-926
- Situation: one event of 300 KB alone passed every test. With 10 to 99 small ones beside it, no event of the module left any more.
- Lesson: the plan of a query changes with the number of rows. Try the large value with 10, 99 and 300 neighbours.

## R-security-specialist-004 — When our code reads a header before a library does, build files that the two read differently
- Hit: 2027-01-01 · By: security of t-927
- Situation: our check of a WebP was right for every file that follows the rules. The decoder also took a frame behind the named end, and the first of two pixel chunks: 505 MB from 19 KB.
- Lesson: try data behind the named end, two parts where one is expected, a flag without its part.

## R-security-specialist-005 — Measure the worst value that a new limit still lets through
- Hit: 2027-01-02 · By: security of t-927
- Situation: a query of 680 names was over the limit and took 12 MB, one of 640 names was under it and took 237 MB.
- Lesson: the worst case sits just under the limit and has the most parts, not the most bytes.

## R-security-specialist-006 — After a limit has worked, test the second try while the first statement still runs
- Hit: 2027-01-02 · By: security of t-928
- Situation: the first try was right in every test. The second one waited for the lock of the first, 50 s each time.
- Lesson: a limit ends our waiting, not the work of the other side. Look at what that side still holds.

## R-security-specialist-007 — Test a limit with two hanging ones, not with one
- Hit: 2027-01-02 · By: the second security round of t-928
- Situation: one old statement cost the others 6 s, two cost them 121 s: one of the two was always due when the other ended.
- Lesson: when a failed step holds the worker for a time and comes again after a shorter wait, two of them starve everybody.

## R-security-specialist-008 — Finish half a request in each later step, once for each place that reads a body
- Hit: 2027-01-02 · By: both security rounds of t-929
- Situation: each step of a stop had its limit, and a request could still begin behind it and be cut. After the repair half a header and half a JSON body got 503, and a raw body still began.
- Lesson: count what begins and what ends. For an order of two steps between threads, run a loop, with the swapped order as the control.
