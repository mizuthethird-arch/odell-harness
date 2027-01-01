# t-911 — repairs of the tests after the attack (commit 1b96eec)

Two attackers, one round: 0 blockers, 5 majors, 9 minors. All are repaired here; without a blocker there is no second round. Lines are those of 1b96eec. The rules stand in t-911.md.

## Cases to add

| #   | Where               | Case                                                                                                                                                                                                                                                                                       |
| --- | ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| A1  | F5, guards.rs       | as in `changes_of_dev_are_not_listed`: the branch adds the link `.github` -> `blueprint`, dev adds the link `devlink`, then the merge; exactly `.github` is listed                                                                                                                         |
| A2  | F5, guards.rs       | a link `old` is moved with `git mv` to `moved`, another link is removed with `git rm`; exactly `moved` is listed                                                                                                                                                                           |
| A3  | F4, coverage.rs     | the empty TOTAL row with a line `test result: FAILED. 0 passed; 1 failed`, with a line `error: test failed`, each alone, once followed by `long_text()`, code 2: FAIL. An empty row first and a real TOTAL of 45.67 behind it: FAIL. The same words in the middle of a line: `no code yet` |
| A4  | F1, F2, test_run.rs | in `modules/bare`, one at a time: `[[test]]` without `tests/` and without `src/lib.rs`; `tests/bills/vat.rs` alone. Exit 1, FAIL, the path is named                                                                                                                                        |
| A5  | F1, test_run.rs     | a stand-in for `find` that prints everything and ends with 1; when the script called it, the run is red                                                                                                                                                                                    |
| A6  | F1, test_run.rs     | `app/tests/a\n::error::x/vat.rs` is red and `assert_no_orders` holds                                                                                                                                                                                                                       |
| A7  | F1, test_run.rs     | `app/tests/bills/vat.rs` as a link to a `.rs` file is named                                                                                                                                                                                                                                |
| A8  | F1, test_run.rs:733 | `pub mod other; // mod vat;` and `pub fn start() {} // mod vat;` do not count                                                                                                                                                                                                              |
| A9  | F1, test_run.rs:547 | good row: `app/src/tests/rules/a.rs`, named in `app/src/tests/rules.rs`, that in `app/src/tests.rs`, that in `app/src/lib.rs`                                                                                                                                                              |
| A10 | F3, commits.rs      | a commit with the body `parent a\nparent b\nparent c` is accepted                                                                                                                                                                                                                          |
| A11 | F6, commits.rs:206  | a side branch merged with `planted.merge(branch, "Merge\n\n- {credit} planted")`: `credit-line: <merge>`                                                                                                                                                                                   |

## To delete or join

- test_run.rs:770-778: one red test and one plain `fn` for each of the two paths are enough.
- test_run.rs:575 or the row at 576-579: one of them goes.
- test_run.rs:829-831: goes.
- test_run.rs:863-873: repeats `assert_lost`; one helper for "exit 1, FAIL, all files ran".
- coverage.rs:308-310: goes; the rest joins `run_that_measures_nothing_is_red`.
- guards.rs:252: only README.md stays.
- commits.rs:210-219: the message with text around it for one credit line only.
- Names: `message_is_not_taken_for_a_parent` also checks long messages; `rows` at test_run.rs:548 hides the imported function `rows`.
