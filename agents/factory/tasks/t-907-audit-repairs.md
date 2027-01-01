# t-907 — The repairs of the audit of `make ci`

- Goal: three faults of the script are repaired, and seven rules of the sheet get their test
- Target: 9e05a66 on feature/T037f-foundation-local-ci
- Order: first the tests (agents/test-writer), then the code (agents/devops-engineer)

## New behaviour, with a new test each (red before the repair)

- **H1, high:** git hooks of the caller do not run in the copy. Today a `pre-merge-commit` hook from `core.hooksPath` or `init.templateDir` can correct the fault (the run is green, GitHub is red) or stop the merge (`conflict with dev` without a conflict). Test: `core.hooksPath` in the git settings of the caller leads to a hook that writes a file and adds it; the steps do not see that file. A second row: a hook that ends with 1; the run is green. Code: `--config core.hooksPath=/dev/null` at the clone.
- **H2, low:** a relative `TMPDIR` works, and nothing is left in the repository of the caller. Today the run breaks after `cd` and leaves the copy. Test: `TMPDIR` is the name of an ignored folder in the caller. Code: make the folder of `mktemp -d` absolute, in the shortest way that a reader understands.
- **H3, low:** a `CI_DOCKERFILE` that cannot be read ends with 2 before the first step. Code: refuse when it is not a file or cannot be read. No test: root can read every file, so the test would depend on the user.

## Rules that the script holds and no test does (green at once, seen red with the break)

The code of auditor 2, proven there. Put each into the file where it belongs (steps, merge, caller or image), not into a file of its own, and make it shorter where you can.

```rust
#[test]
fn the_copy_shares_no_file_with_the_caller() -> Checked {
    let planted = Planted::new("no-shared-file")?;
    let shared = "find .git/objects -type f -links +1 > \"$log/one.shared\"";
    planted.step("one", shared)?;
    planted.run()?;
    assert_eq!(planted.seen("one", "shared")?, "");
    Ok(())
}

#[test]
fn a_second_line_of_an_order_stops_the_run() -> Checked {
    let planted = Planted::new("second-line")?;
    let line = "run: make -f Makefile two\n          three";
    planted.commit(
        "caller",
        WORKFLOW,
        &workflow_of(&step_of("The odd one", line)),
    )?;
    let run = planted.run()?;
    let message = "cannot run the step The odd one";
    assert_no_problems(&planted.problems_of_stop(&run, 2, message)?);
    Ok(())
}

#[test]
fn a_step_that_deletes_its_summary_takes_no_step_away() -> Checked {
    let planted = Planted::new("deleted-summary")?;
    planted.step("two", "rm \"$GITHUB_STEP_SUMMARY\"")?;
    let run = planted.run()?;
    assert_eq!(planted.calls()?, ALL, "{}", run.text);
    assert_eq!(run.code, Some(0), "{}", run.text);
    Ok(())
}

#[test]
fn a_blank_in_the_temp_folder_and_in_the_image_file() -> Checked {
    let planted = Planted::new("blanks everywhere")?;
    let steps = [("Image", "ci-image"), ("After", "one")];
    planted.commit("caller", WORKFLOW, &workflow(&steps))?;
    planted.write("the other.Dockerfile", "FROM other\n")?;
    let run = planted.run_with(&[("CI_DOCKERFILE", "../the other.Dockerfile")])?;
    assert_eq!(run.code, Some(0), "{}", run.text);
    assert_eq!(planted.seen("ci-image", "image")?, "FROM other\n");
    assert!(
        planted.left_over()?.is_empty(),
        "{:?}",
        planted.left_over()?
    );
    Ok(())
}

#[test]
fn an_image_file_in_a_missing_folder_ends_with_2() -> Checked {
    let planted = Planted::new("no-folder-of-image")?;
    let run = planted.run_with(&[("CI_DOCKERFILE", "../nothing/here.Dockerfile")])?;
    assert_no_problems(&planted.problems_of_stop(&run, 2, "")?);
    Ok(())
}

#[test]
fn a_stopped_run_is_not_green() -> Checked {
    let planted = Planted::new("stopped")?;
    let mut problems = Vec::new();
    for signal in ["INT", "TERM", "HUP"] {
        // The step is a child of the script and ends with 0 itself.
        planted.step("three", &format!("kill -{signal} $PPID"))?;
        let run = planted.run()?;
        if run.code == Some(0) || run.out.contains("green:") {
            problems.push(format!("{signal}: {:?}: {}", run.code, run.text));
        }
        for path in planted.left_over()? {
            problems.push(format!("{signal}: {} is left", path.display()));
        }
    }
    assert_no_problems(&problems);
    Ok(())
}

#[test]
fn a_repository_that_git_cannot_read_ends_with_2() -> Checked {
    let planted = Planted::new("broken-index")?;
    planted.write("caller/shared.txt", "not committed\n")?;
    planted.write("caller/.git/index", "broken\n")?;
    let run = planted.run()?;
    assert_no_problems(&planted.problems_of_stop(&run, 2, "")?);
    Ok(())
}
```

The breaks: the unknown line of a step ignored; TERM and HUP end with 0; a deleted summary stops the run; the quotes of `$folder` and `$other_image` taken out; `--no-local` taken out; a failing `git status` ignored; `realpath` without `-m`.

## Left out on purpose

A test for `--no-edit` (needs the program `script`), for the number of the seconds, for a second Ctrl-C inside the deletion, and for the times in the index.
