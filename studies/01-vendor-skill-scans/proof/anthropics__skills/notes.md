# anthropics/skills

Pinned public main [6e83444ffacecd38b93d1be8381967de84a427f6](https://github.com/anthropics/skills/tree/6e83444ffacecd38b93d1be8381967de84a427f6). 20 tracked SKILL.md files.

README.md identifies the 19 entries under skills/ as examples and template/SKILL.md as a starter template. Compare skill discovery with 19 installed examples.

[Source README](https://github.com/anthropics/skills/blob/6e83444ffacecd38b93d1be8381967de84a427f6/README.md)

## Static review

11 substantiated findings, 3 false positives, 1 unresolved judgments and 96 informational rows. One raw diagnostic counts once. One skill or repeated example can contribute several. A floating install can resolve to different releases on fresh installations. Size limits, pairwise merge suggestions, scoped absence and standalone portability observations are excluded from defect totals.

* The MCP evaluation runner defaults to a retired Claude 3.7 Sonnet model. The documented command also supplies a retired model. Thirty-six other retirement reports occur in classification, history, migration guidance or example metadata. [Function default](https://github.com/anthropics/skills/blob/6e83444ffacecd38b93d1be8381967de84a427f6/skills/mcp-builder/scripts/evaluation.py#L223) · [CLI default](https://github.com/anthropics/skills/blob/6e83444ffacecd38b93d1be8381967de84a427f6/skills/mcp-builder/scripts/evaluation.py#L324) · [Retirement schedule](https://platform.claude.com/docs/en/about-claude/model-deprecations)
* The Claude API skill’s 1,068-character description exceeds the 1,024-character format limit. [Source](https://github.com/anthropics/skills/blob/6e83444ffacecd38b93d1be8381967de84a427f6/skills/claude-api/SKILL.md#L3) · [Specification](https://agentskills.io/specification)

### Counts by diagnostic

| Diagnostic | Confirmed | False | Unclear | Info |
|---|---:|---:|---:|---:|
| body-too-large | 0 | 0 | 0 | 3 |
| bundle-file-unreferenced | 0 | 1 | 1 | 4 |
| checks.lint.missing | 0 | 0 | 0 | 1 |
| checks.test.missing | 0 | 0 | 0 | 1 |
| description-no-when | 0 | 2 | 0 | 0 |
| description-too-long | 1 | 0 | 0 | 0 |
| files.large | 0 | 0 | 0 | 36 |
| format-problem | 0 | 0 | 0 | 2 |
| install-unpinned | 7 | 0 | 0 | 0 |
| instructions.missing | 0 | 0 | 0 | 1 |
| legacy-model-id | 3 | 0 | 0 | 36 |
| scan-warning | 0 | 0 | 0 | 5 |
| script-lint | 0 | 0 | 0 | 7 |

### Dokimi backlog from false positives

* **Font licenses described as removable loose files.** The source points to the bundled font directory and the license notices travel with those fonts. Recognize directory references and companion license notices when evaluating bundle reachability. [skills/canvas-design/SKILL.md:108](https://github.com/anthropics/skills/blob/6e83444ffacecd38b93d1be8381967de84a427f6/skills/canvas-design/SKILL.md#L108)
* **Task-specific descriptions marked as missing a trigger.** Cue-word matching misses direct task descriptions. Report cue absence as an editorial hint. Accept clear alternatives such as “load before”, “ideal for” and “triggers after”; measure actual selection separately. [skills/theme-factory/SKILL.md](https://github.com/anthropics/skills/blob/6e83444ffacecd38b93d1be8381967de84a427f6/skills/theme-factory/SKILL.md)

The ledger records source locations and verdicts. The also_reported_by field maps repeated static-eval findings to their originals. The raw JSON retains thresholds, hint signals, packaged-file inventories and runner limits. No vendor scripts were run and no live host selection, model response or task outcome was measured.
