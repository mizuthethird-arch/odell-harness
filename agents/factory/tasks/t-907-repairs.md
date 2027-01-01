# t-907 — The repairs of the tests of `make ci`

- Goal: the eight findings of the attacker on the tests are repaired before the build
- Target: 0ab88bc on feature/T037f-foundation-local-ci
- Decided by the Coordinator: all eight are taken. An empty `CI_DOCKERFILE` means "not set"; a test for it is one more row, not a new test.

## Findings

### 1. BLOCKER: the interrupt test is always red in the CI

- **Test:** `an_interrupted_run_leaves_nothing_and_is_not_green`, `planted.rs:251`.
- **Fault:** it starts a program named `kill`, and the workspace image has none.
- **Proof, image:**
  - I listed both layers of the pinned `rust:1.101.0-slim-trixie` image. `env`, `seq`, `mktemp`, `bash` and `mawk` are there, `kill` is not.
  - In Debian trixie only `procps` holds `usr/bin/kill`.
  - `procps` is not among the 94 packages that `git make pkg-config libssl-dev` and the compiler packages pull in.
- **Proof, run:** with a PATH without `kill`, 31 passed and 1 failed: `Os { code: 2, kind: NotFound }`.
- **Change:** replace the `Command::new("kill")…` line with:

```rust
        // The image of the workspace has no program `kill`, every shell has the word.
        let order = "kill -INT -- \"$1\"";
        Command::new("bash")
            .args(["-c", order, "bash", &group])
            .status()?;
```

### 2. MAJOR: wrong green, a step without a name is left out in silence

- **Rule:** point 4, "a later step is never left out in silence".
- **Fault:** every planted step has a name. A script that looks for `- name:` skips `- run: cargo test`, which GitHub runs.
- **Proof:** that variant passes all 32.
- **Change:** in `steps.rs`:

```rust
/// GitHub runs a step without a name too, so it must not be left out in silence.
#[test]
fn a_step_of_another_form_without_a_name_stops_the_run() -> Checked {
    let planted = Planted::new("no-name")?;
    let steps = workflow(&STEPS) + "\n      - run: cargo test\n";
    planted.commit("caller", WORKFLOW, &steps)?;
    let run = planted.run()?;
    assert_no_problems(&planted.problems_of_stop(&run, 2, "cannot run the step")?);
    Ok(())
}
```

### 3. MAJOR: wrong green, an error in the middle of the script can end with 0

- **Rule:** point 8, 0 only when every step ended with 0.
- **Fault:** no test makes the script itself fail after the first step. An exit trap that loses the code is not seen.
- **Proof:** a variant whose trap ends with 0 after such an error passes all 32.
- **Change:** in `steps.rs`:

```rust
/// The summary file is gone, so the script may fail itself. That is never a green run.
#[test]
fn an_error_in_the_middle_is_not_green() -> Checked {
    let planted = Planted::new("error-in-the-middle")?;
    planted.step("two", "rm \"$GITHUB_STEP_SUMMARY\"; exit 1")?;
    let run = planted.run()?;
    assert_ne!(run.code, Some(0), "{}", run.text);
    assert!(!run.text.contains("green:"), "{}", run.text);
    Ok(())
}
```

### 4. MAJOR: `CI_DOCKERFILE` set to a folder gives a green line that lies

- **Rule:** the `CI_DOCKERFILE` section.
- **Fault:** a check with `-e` accepts a folder. The copy then fails and the committed image is built, but the last line still says `(image from CI_DOCKERFILE)`.
- **Proof:** the variant with `-e` and a copy error that is ignored passes all 32.
- **Change:** the body of `a_file_that_does_not_exist_ends_with_2` in `image.rs`:

```rust
    for file in ["../nothing.Dockerfile", ".."] {
        let run = planted.run_with(&[("CI_DOCKERFILE", file)])?;
        assert_no_problems(&planted.problems_of_stop(&run, 2, "")?);
    }
```

### 5. MAJOR: the docker check can be empty

- **Rule:** point 1, `docker does not answer`.
- **Fault:** the stand-in fails at every call. A script that only asks `docker --version` passes, although that works without a running service.
- **Proof:** the `docker --version` variant passes all 32.
- **Change:** in `a_docker_that_does_not_answer_ends_with_2`:

```rust
    // The program is there and knows its version, but the service does not run.
    let client =
        "#!/bin/sh\ncase \"$*\" in --version | -v | 'compose version') exit 0 ;; esac\nexit 1\n";
    planted.program("stand-ins/docker", client)?;
```

### 6. MAJOR: nothing checks the right to execute `scripts/make/ci.sh`

- **Fault:** the tests plant their own copy with 755. `platform_ci/files.rs` looks only into `scripts/make/ci/`.
- **Proof:** with mode 644, `local_ci` stays at 32 green, and neither `platform_ci` nor the container tests of `testkit` report it. `make ci` says `Permission denied`, Error 126.
- **Change:** in `caller.rs`, with `use std::os::unix::fs::PermissionsExt;` and `SCRIPT`, `repo_file` added to the import from `planted`:

```rust
/// The last rule of the Makefile starts the file itself.
#[test]
fn the_script_may_be_executed() -> Checked {
    let mode = fs::metadata(repo_file(SCRIPT))?.permissions().mode();
    assert_eq!(mode & 0o111, 0o111, "{SCRIPT} is not executable");
    Ok(())
}
```

### 7. MINOR: three git rules are held only in part

Each of these variants passes all 32:

- **A tag named `dev`:** `git fetch <address> dev` takes the tag before the branch, so the run can be green on an old `dev`. In `the_newest_dev_comes_from_the_address_of_origin`, before the commit on `origin`:

```rust
    // A tag of the same name must not take the place of the branch.
    planted.git("origin", &["tag", "dev"])?;
```

- **Only three variables unset** (`GIT_DIR`, `GIT_INDEX_FILE`, `GIT_WORK_TREE`): with `GIT_OBJECT_DIRECTORY` set, the run writes into the caller's repository. In `the_repository_of_the_caller_stays_as_it_is`:

```rust
    let objects = format!("{git}/objects");
    // and as a new row of the loop:
        (
            "GIT_OBJECT_DIRECTORY",
            "",
            0,
            &[("GIT_OBJECT_DIRECTORY", &*objects)],
        ),
```

- **`status.showUntrackedFiles=no` at the caller:** an untracked file is not refused. In `work_that_is_not_committed_is_refused`, after `Planted::new`:

```rust
        planted.write("home/.gitconfig", "[status]\n\tshowUntrackedFiles = no\n")?;
```

### 8. MINOR: the table breaks with odd names or a last summary without a line end

- **Rule:** point 7.
- **Fault:** these variants pass all 32: names used as a `printf` format, `echo -e`, unquoted names, and no line end before the table.
- **Change:** in `steps.rs`:

```rust
#[test]
fn odd_names_and_a_summary_without_a_line_end_keep_the_table() -> Checked {
    let planted = Planted::new("odd-names")?;
    let names = ["100 %s of * and $HOME", "a \\n in   it", "it's `last`"];
    let steps = [(names[0], "one"), (names[1], "two"), (names[2], "three")];
    planted.commit("caller", WORKFLOW, &workflow(&steps))?;
    planted.step("three", "printf 'no line end' >> \"$GITHUB_STEP_SUMMARY\"")?;
    let run = planted.run()?;
    assert_eq!(names_of(&run.rows()?), names, "{}", run.text);
    Ok(())
}
```
