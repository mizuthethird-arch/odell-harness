# t-907 — The repairs of the security check

- Goal: `make ci` writes nothing through a link, and shows no value of a variable in the list of processes
- Target: d51d711 on feature/T037f-foundation-local-ci
- Order: first the tests (agents/test-writer), then the code (agents/devops-engineer)

## F1, medium: a link in the branch makes the run overwrite a file of the developer

With `CI_DOCKERFILE` set, `cp` follows a link at `docker/workspace.Dockerfile` or at `docker`.

- **Behaviour:** when `CI_DOCKERFILE` is set and the path in the copy is not the file itself, the run ends with 2 and `docker/workspace.Dockerfile is a link`, after the merge and before the first step.
- **Test** (image.rs, two rows): the branch has the file as a link to a file outside of the copy, and `docker` as a link to a folder outside. Each ends with 2, says so, starts no step, and the file outside has its old content.
- **Code:** one check: `realpath -m` of the path is the path in the copy.

## F2, low: the password of a proxy stands in the list of processes

`env -i NAME=value … make` puts every value on a command line that other users of the machine can read.

- **Behaviour:** the same variables as today reach a step, and no value of the caller stands in the arguments of a program that the script starts.
- **Test** (caller.rs): a stand-in for `env`, first in PATH, writes its arguments into the log and starts the real one; with `HTTPS_PROXY` set to an address with a planted password, the password is not in that log, and the step gets the variable. The test stays true when the script does not call `env` at all.
- **Code:** instead of `env -i` with values, name only what must go: read the names of all exported variables from `env -0` (it also shows exported functions, as `BASH_FUNC_make%%`, and `SHELLOPTS`), and give `env` one `--unset=<name>` for each that is not in `allowed_variables`, then the four values of the script itself. The list of allowed names stays the only list.

The other tests stay as they are. `only_the_allowed_variables_reach_a_step` holds the rest.

## Round 2 (target f1e9a00)

- **F1b, medium:** the branch makes `docker/workspace.Dockerfile` a folder, and in it lies a link with the file name of the given `CI_DOCKERFILE` to a file of the developer. `realpath` of the folder is the right path, and `cp` copies into the folder, through the link.
  - Behaviour: when `CI_DOCKERFILE` is set, the path in the copy must be a regular file that is no link and has no link above it. Else: exit 2, before the first step, `docker/workspace.Dockerfile is not a plain file` (one message for all cases, it replaces `is a link`).
  - Test: a third row in `a_link_at_the_place_of_the_image_file_ends_with_2` (image.rs), and the new message in all rows. Code: one more condition, `[ ! -f … ]`.
- **N1, low:** with `SHELLOPTS=allexport` of the caller, variables that the script makes later reach a step. Test: `("SHELLOPTS", "allexport")` in the refused list of `only_the_allowed_variables_reach_a_step`. Code: `set +a` at the start.
- **W1, medium, found by test writer 5:** `wait "$!"` after `mapfile < <(env -0)` fails now and then although all was read (1 of 100 runs of the suite, 3 of 6000 alone), and the run ends with 2 for no reason. Code: `env -0` writes into a file in the folder of `mktemp -d` (rights 0700, deleted at the end), its exit code is checked, then the file is read. No new test: the suite shows it when it runs often.
- **W2, low, named by builder 4:** the file of W1 holds the values of all variables of the caller, secrets too, until the run ends, and after `kill -9` it stays on the disk. Code: only the names go into the file, `env -0 | cut -z -d= -f1` (pipefail is set, so the exit code of `env` still counts), and the loop goes over the names. No new test: `only_the_allowed_variables_reach_a_step` holds the result.
