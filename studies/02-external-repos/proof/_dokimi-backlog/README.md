# Dokimi backlog from the lab

One file per item: bugs (B-), gaps (G-), feature ideas (F-). Each says what was seen, the evidence run, the fix or design, and how to test it.
Status: open | fix drafted | PR on fork | upstream.

| ID | Kind | Title | Status |
|---|---|---|---|
| B-001 | bug | reach/skill-reach drop CLAUDE_CODE_OAUTH_TOKEN, so subscription runs fail "Not logged in" | draft PR on fork (vchamarthi/dokimi#95) |
| G-002 | gap | Codex harness cannot use a ChatGPT (subscription) login in isolated runs | upstream PR intel/dokimi#1582 |
| F-003 | feature | Preflight auth check before paid runs (fail in 1 s with a clear message, not per-scenario errors) | draft PR on fork (vchamarthi/dokimi#101) |
| B-004 | bug | A miscopied marker is reported as "truncated" | draft PR on fork (vchamarthi/dokimi#95) |
| F-005 | feature | `--reps` and majority vote; re-check only surprising cells | draft PR on fork (vchamarthi/dokimi#98) |
| F-006 | feature | Explain each cell against the harness's declared rules, with fix hints | upstream PR intel/dokimi#1580 |
| G-007 | gap | reach does not model the external-import approval (new class `held`) | draft PR on fork (vchamarthi/dokimi#98) |
| G-008 | gap | trigger-probe default 3 turns cuts recall; mark the run suspect | draft PR on fork (vchamarthi/dokimi#95) |
| G-009 | gap | No working spend cap on subscription providers; add --max-calls | draft PR on fork (vchamarthi/dokimi#101) |
| F-010 | feature | Flag evals that name their skill; derive implicit trigger queries | draft PR on fork (vchamarthi/dokimi#97) |
| F-011 | feature | Report overlapping skills as a boundary problem with shared terms | draft PR on fork (vchamarthi/dokimi#97) |
| B-012 | bug | trigger-probe calls a working skill "not listed" when folder name differs | draft PR on fork (vchamarthi/dokimi#95) |
| F-013 | feature | One flag for a valid novelty judge setup on a subscription | upstream PR intel/dokimi#1578 |
| G-014 | gap | Question generation treats the product label as a real package | draft PR on fork (vchamarthi/dokimi#100) |
| F-015 | feature | `arms run --reps N` with paired deltas and a noise floor | draft PR on fork (vchamarthi/dokimi#99) |
| G-016 | gap | eval leak checks 0 generated questions (no grading block); headroom never flags judge-graded sets | draft PR on fork (vchamarthi/dokimi#100) |
| A-001 | bug | repo scan fails `actions/<name>` in a .github/ guidance file | draft PR on fork (vchamarthi/dokimi#96) |
