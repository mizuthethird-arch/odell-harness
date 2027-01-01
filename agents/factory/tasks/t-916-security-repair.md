# t-916 — The repair of the security check (F1)

- Goal: the generator of the secrets never writes through a link
- Target: a0bb5a8 on feature/T029-foundation-compose, pull request 347
- Found by: agents/security-specialist, 2027-01-01, severity low, new with this change: a link at `docker/mysql/01-databases.sql` to a tracked file ends with 0, and the passwords of MySQL land in that file

## Interface

Before it makes, changes or reads anything, the generator looks at these six paths below the root, in this order:
`secrets`, `docker`, `docker/mysql`, `docker/mysql/01-databases.sql`, `env`, `env/dev.env`.
The first one that is a link, also a link to nowhere, ends the program with 1 and the text `secrets: <path> is a link`. Nothing is written: no secret, no SQL, no settings, no new folder, no changed mode, neither in the repository nor behind the link.

## Tests (agents/test-writer, app/tests/platform_secrets.rs)

The test `a_link_in_place_of_a_folder_with_secrets_is_an_error` grows to all six paths, or a second test stands beside it, whichever is shorter:

- a folder: the link leads to a folder outside that holds what the real one held
- a file: the link leads to a file with content, and once to nowhere
- each time: it ends with 1, the error names the path and says that it is a link, and the whole tree, with the target of the link, its content and its mode, is the same before and after

Red before the repair: `docker`, `docker/mysql/01-databases.sql`, `env`, `env/dev.env`, and `docker/mysql` too, because its error comes after the secrets are made.

## Code (agents/backend-engineer, app/src/cli/secrets.rs)

One small function at the start of the run replaces the check in `create_private_folder`. Nothing else changes.

## Out of scope

A link of a single file inside `secrets/`: a link to nowhere is refused already, and a link to a file with content is only read. A change between the look and the write: the folder belongs to the developer.
