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
