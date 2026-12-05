# google-gemini/gemini-skills

Pinned public main [c4d0c62c1240e08a90546186bf320600ab6a039a](https://github.com/google-gemini/gemini-skills/tree/c4d0c62c1240e08a90546186bf320600ab6a039a). 4 tracked SKILL.md files.

README.md lists four Gemini API skills, with installation instructions for several clients. Google labels this an unsupported Google product. The repository's performance figures are vendor claims from a different experiment.

[Source README](https://github.com/google-gemini/gemini-skills/blob/c4d0c62c1240e08a90546186bf320600ab6a039a/README.md)

## Static review

4 substantiated findings, 0 false positives, 0 unresolved judgments and 19 informational rows. One raw diagnostic counts once. One skill or repeated example can contribute several. A floating install can resolve to different releases on fresh installations. Size limits, pairwise merge suggestions, scoped absence and standalone portability observations are excluded from defect totals.

* The CLI skill sends a script from the mutable main branch straight to the shell. Three entries also recommend floating dependency installs. All eight retirement mentions occur in history, migration tables or explicit legacy comparisons. [CLI installation](https://github.com/google-gemini/gemini-skills/blob/c4d0c62c1240e08a90546186bf320600ab6a039a/skills/gemini-api-cli/SKILL.md#L16)

### Counts by diagnostic

| Diagnostic | Confirmed | False | Unclear | Info |
|---|---:|---:|---:|---:|
| body-too-large | 0 | 0 | 0 | 2 |
| checks.lint.missing | 0 | 0 | 0 | 1 |
| checks.test.missing | 0 | 0 | 0 | 1 |
| install-unpinned | 3 | 0 | 0 | 0 |
| instructions.missing | 0 | 0 | 0 | 1 |
| legacy-model-id | 0 | 0 | 0 | 8 |
| pipe-to-shell | 1 | 0 | 0 | 0 |
| scan-warning | 0 | 0 | 0 | 5 |
| script-lint | 0 | 0 | 0 | 1 |

### Dokimi backlog from false positives

No false reports identified in the scoped diagnostic rows.

The ledger records source locations and verdicts. The also_reported_by field maps repeated static-eval findings to their originals. The raw JSON retains thresholds, hint signals, packaged-file inventories and runner limits. No vendor scripts were run and no live host selection, model response or task outcome was measured.
