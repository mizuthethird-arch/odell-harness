# Knowledge: Rust

## K-rust-001 — A Debug text writes a line end as two signs
- Status: PROVEN
- Verified: 2026-12-31 · Source: failing test of T003
- Detail: `first\ntoken: X` holds the word `ntoken`. A search for names in such a text must know the escaped forms of line end and tab.

## K-rust-002 — A request that is cancelled or panics leaves middleware early
- Status: PROVEN
- Verified: 2026-12-31 · Source: audit of T003 over TCP
- Detail: code after `next.run(..).await` never runs. A guard that writes on drop does.

## K-rust-003 — catch_unwind does not silence the panic text
- Status: PROVEN
- Verified: 2026-12-31 · Source: audit of T003
- Detail: the hook prints the text to stderr first. A secret in it is out. One hook for the whole process writes a safe line.

## K-rust-004 — serde_yaml_ng has no repeated anchors and an advisory
- Status: PROVEN
- Verified: 2026-12-31 · Source: T010, T037 spec attack
- Detail: use saphyr. The advisory is RUSTSEC-2024-0449 of unsafe-libyaml.

## K-rust-005 — sqlx needs tls-rustls for a fresh MySQL 8.4
- Status: PROVEN
- Verified: 2026-12-31 · Source: auditor of T019
- Detail: without TLS the first login of a new server is refused.

## K-rust-006 — The error text of serde_json can show the value that it refused
- Status: PROVEN
- Verified: 2027-01-01 · Source: test writer 2 of t-916
- Detail: never pass it on when the file holds a secret. Say only which file is wrong.

## K-rust-007 — `fs::write` and `set_permissions` follow a link, `create_new` does not
- Status: PROVEN
- Verified: 2027-01-01 · Source: security check of t-916, a link that took 41 passwords into a tracked file
- Detail: a program that writes secrets looks at the file, its folder and the folders above it with `is_symlink()` before it writes anything.

## K-rust-008 — The quotes of `?text` protect a secret in a log line: do not remove them for looks
- Status: PROVEN
- Verified: 2027-01-01 · Source: audit, two security rounds, three builders and writers of t-917
- Detail: `?` writes a line break as two signs, so a rule that ends at white space hides the whole secret, and it keeps a text that is JSON from being read as JSON. As a plain field both show a password. Two repairs each opened a new gap: a wider rule swallowed the name of a later secret, and writing the breaks out missed a cause that is JSON. When the way a text is written changes, run old and new side by side: the break before, inside and behind the secret, and the whole text as a JSON object and list.
