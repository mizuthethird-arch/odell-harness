# T003 attacks on the tests, round 1 (suite add1b9b)

Known before the round: "basic auth failed" hides a word too much; `make unit m=kernel` finds no unit_* file; the case "hides x-powered-by" cannot fail.

## Attacker 1 (one to one): 0 blockers, 2 majors, 4 minors

1. MAJOR a handler cannot learn the request id the layer made; with a refused id it still reads the refused one. DECIDED: the layer puts a RequestId into the request extensions and replaces the header; test with no id, bad id, UUID: handler = answer = line. (T009 uses it.)
2. MAJOR the OpenTelemetry case tests only a second writer. DECIDED: rename it here to what it checks (every writer gets the scrubbed line); the ledger case is repeated in T004 with a real exporter (plan-corrections 50).
3. minor trace ids: two different spans in one test, one not sampled.
4. minor the line of a 500: DECIDED: `cause` stays, plain text without extra quotes, compared exactly.
5. minor a refused id: the line has the new id too, never the refused one.
6. minor a line with fields only, without a message, is written.

## Attacker 2 (false green): 0 blockers, 4 majors, 5 minors. T003 PAUSES here; attackers 3..10 after the CI is merged.

1. MAJOR redact: rows resetCode, verification_code, code_hash (today only Pin_Code, which `pin` hides).
2. MAJOR a number under `code` in redact() and in a line, also as a top-level field.
3. MAJOR query names csrf and signature (and code, token): values with `,` and `;` are hidden whole.
4. MAJOR a Basic word without a secret name before it ("bank refused Basic X").
5. minor hidden list items that are numbers or lists: ["pin",987654], ["set-cookie",["sid=X"]].
6. minor `user[password]` in redact(): a row with [ ].
7. minor whole names: a row x-real-ip-count (stays). DECIDED: x_real_ip counts like x-real-ip and is hidden.
8. minor one ordinary answer header (content-type) is in the line.
9. minor null under a secret key. DECIDED: redact() hides it, a line keeps null; one row each.
