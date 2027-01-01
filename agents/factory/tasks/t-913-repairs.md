# t-913 — repairs of the new tests after the attack (commit b9abc18)
One attacker, one round: 0 blockers, 4 majors, 4 minors; no correct solution was refused. All are repaired here. Lines are those of b9abc18. `row`, `make` and `UNDER_THE_LIMIT` are the names of coverage.rs.

| # | Where | What to add or change |
|---|---|---|
| B1 | `empty_table_of_a_run_that_failed_is_red`, coverage.rs:425 | `test result: ok. 1 passed`, `row`, `test result: ok. 1 passed`, `UNDER_THE_LIMIT`, with 2: a result line before and behind the row |
| B2 | new test in coverage.rs | nothing is kept from the crate before: `app`, a trait crate `crates/kernel`, `modules/venue` with code. venue answers once only `NOTHING_TO_MEASURE` and once only `UNDER_THE_LIMIT`, both with 2: venue FAIL, kernel `no code yet` |
| B3 | `links_are_named_alone`, test_run.rs:979, and `assert_links`, :907 | "left out" is proven by the calls: `planted.stand_in("find", FIND_THAT_FAILS)` before the links are made, and in `assert_links` no call `find files` |
| B4 | `failing_search_for_links_is_red`, test_run.rs:1034 | the two other searches are left out and cargo runs all the same. Plant a lost file (`app/src/lost.d/vat.rs` for unit, `app/tests/lost.d/vat.rs` for integration) and `[[test]]` in `app/Cargo.toml`, empty that file again at the end of a round; `forget_calls()`, then `run_script` in place of `assert_red`, which runs twice; neither `no mod line names` nor `own test target` in the text; `files_that_ran == all_files_ran(kind)` |
| B5 | the table of B1 | `{row}{make} Terminated` and `{row}{make} Error 2`, both with 2 |
| B6 | the table of B1 | `{row}test result: ok. 0 passed` and then `UNDER_THE_LIMIT`, with 2 |
| B7 | `crate_without_a_line_to_measure_has_no_code_yet`, coverage.rs:298, and the table of B1 | the sheet has changed: make must end with 2. `row` and `UNDER_THE_LIMIT` with 2 is `no code yet`; the same with 0, 1, 101 and 137 is FAIL |
| B8 | `FIND_THAT_FAILS`, test_run.rs:144 | a search for files written with `! -type l` counts as `files`: put `*" ! -type l "* \| *" -not -type l "*) search=files ;;` first. A mode `first` fails only the first `find links` of a run, counted in `CALLS_FILE`; the test of B4 runs with `links` and with `first` |

These correct forms must stay green: one `find` for each folder with an error flag, a file search with `! -type l`, H1 as a loop in bash or as awk.
