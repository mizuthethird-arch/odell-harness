# Knowledge: tools

## K-tool-001 — GitHub's own merge writes the account's email into the commit
- Status: PROVEN
- Verified: 2026-12-31 · Source: `git log` of the first pull request merged in barpraza-server
- Detail: the merge button and the merge API use the address of the account unless "Keep my email addresses private" is on. The reviewer therefore makes the `--no-ff` merge commit locally with the noreply address, and exactly that commit is pushed to `dev`. GitHub then marks the pull request as merged.

## K-tool-002 — A coverage image fails behind a proxy with UnknownIssuer
- Status: REPORTED-ONLY
- Verified: 2026-12-31 · Source: reports of the T003 builder and auditor
- Detail: rustup inside the image build does not know the certificate of the proxy. A copy of the Dockerfile outside the repository with the CA bundle added builds; the Dockerfile in the repository stays unchanged. Start `dockerd` first.
