# cursor/plugins

Pinned public main [2d63484fd8cfee92618c79d2131d5e53822cb40f](https://github.com/cursor/plugins/tree/2d63484fd8cfee92618c79d2131d5e53822cb40f). 175 tracked SKILL.md files.

README.md describes a marketplace with first-party and third_party plugins. pstack/README.md lines 16–32 explicitly documents different installation roots and generated Claude adaptations. Its 59 generated skill copies are not 59 additional independent installations. pstack/README.md line 285 describes dormant automation entries. Three tracked .mdc files are under create-plugin/rules/ and cursor-team-kit/rules/.

[Source README](https://github.com/cursor/plugins/blob/2d63484fd8cfee92618c79d2131d5e53822cb40f/README.md)

## Static review

9 substantiated findings, 16 false positives, 2 unresolved judgments and 323 informational rows. One raw diagnostic counts once. One skill or repeated example can contribute several. A floating install can resolve to different releases on fresh installations. Size limits, pairwise merge suggestions, scoped absence and standalone portability observations are excluded from defect totals.

* An unquoted colon followed by a space makes one first-party entry unreadable as YAML. Catalog eval reports a load error. Two partner-contributed X entries also have invalid declared names that differ from their directory names. [Compatibility entry](https://github.com/cursor/plugins/blob/2d63484fd8cfee92618c79d2131d5e53822cb40f/agent-compatibility/skills/check-agent-compatibility/SKILL.md#L3) · [X entry](https://github.com/cursor/plugins/blob/2d63484fd8cfee92618c79d2131d5e53822cb40f/third_party/x/skills/x-api-mcp-guide/SKILL.md#L2)
* The pstack marketplace installs separate harness variants. Its 44 mirror-difference rows count both sides of 22 comparisons. A difference is expected when the documented build rewrites client instructions. [Generation contract](https://github.com/cursor/plugins/blob/2d63484fd8cfee92618c79d2131d5e53822cb40f/pstack/README.md#L30)

The optional paid granularity follow-up was estimated at $24.5 with a $49 ceiling. It was not executed.

### Counts by diagnostic

| Diagnostic | Confirmed | False | Unclear | Info |
|---|---:|---:|---:|---:|
| body-too-large | 0 | 0 | 0 | 1 |
| bundle-file-unreferenced | 0 | 0 | 2 | 4 |
| description-no-when | 0 | 16 | 0 | 0 |
| description-too-long | 1 | 0 | 0 | 0 |
| duplicate | 0 | 0 | 0 | 38 |
| duplicate-skill | 0 | 0 | 0 | 61 |
| files.large | 0 | 0 | 0 | 22 |
| format-problem | 0 | 0 | 0 | 3 |
| frontmatter-parse | 1 | 0 | 0 | 0 |
| frontmatter-unknown-key | 0 | 0 | 0 | 7 |
| granularity-merge | 0 | 0 | 0 | 10 |
| install-unpinned | 1 | 0 | 0 | 0 |
| instructions.missing | 0 | 0 | 0 | 1 |
| link-escapes-skill | 0 | 0 | 0 | 120 |
| mirror-drift | 0 | 0 | 0 | 44 |
| name-conflict | 0 | 0 | 0 | 2 |
| name-format | 2 | 0 | 0 | 0 |
| name-mismatch | 2 | 0 | 0 | 0 |
| path-escapes-skill | 0 | 0 | 0 | 5 |
| pipe-to-shell | 2 | 0 | 0 | 0 |
| scan-warning | 0 | 0 | 0 | 5 |

### Dokimi backlog from false positives

* **Task-specific descriptions marked as missing a trigger.** Cue-word matching misses direct task descriptions. Report cue absence as an editorial hint. Accept clear alternatives such as “load before”, “ideal for” and “triggers after”; measure actual selection separately. [cursor-team-kit/skills/check-compiler-errors/SKILL.md](https://github.com/cursor/plugins/blob/2d63484fd8cfee92618c79d2131d5e53822cb40f/cursor-team-kit/skills/check-compiler-errors/SKILL.md)

The ledger records source locations and verdicts. The also_reported_by field maps repeated static-eval findings to their originals. The raw JSON retains thresholds, hint signals, packaged-file inventories and runner limits. No vendor scripts were run and no live host selection, model response or task outcome was measured.
