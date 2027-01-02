# Archive: small traps of tests
K-test-006 lives on in R-auditor-003 and K-test-033. K-test-018 matters only for a change of the commit check of the CI.

## K-test-006 — A copied target/ tests the old folder
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 1 of t-037
- Detail: `env!("CARGO_MANIFEST_DIR")` is built into the test program. Copies with `target/` all tested one folder, and every break looked red.

## K-test-018 — git repairs broken bytes of a commit message by itself
- Status: PROVEN
- Verified: 2026-12-31 · Source: tester 4 of t-037
- Detail: set `i18n.commitEncoding` to an unknown name to plant them; without it the mutant that skipped such messages stayed green.
