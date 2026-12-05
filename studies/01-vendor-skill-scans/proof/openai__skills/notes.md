# openai/skills

Pinned public main [49f948faa9258a0c61caceaf225e179651397431](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431). 44 tracked SKILL.md files.

README.md lines 1–2 mark this catalog deprecated and point to openai/plugins. The tree retains 39 curated skills and five system skills under hidden directory names. Treat this as a migration snapshot.

[Source README](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/README.md)

## Static review

31 substantiated findings, 14 false positives, 5 unresolved judgments and 57 informational rows. One raw diagnostic counts once. One skill or repeated example can contribute several. A floating install can resolve to different releases on fresh installations. Size limits, pairwise merge suggestions, scoped absence and standalone portability observations are excluded from defect totals.

* Both copies of the OpenAI model guide list retired models under current recommendations. Treat this as a deprecated distribution. [Curated model list](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/openai-docs/references/latest-model.md#L16) · [Deprecations](https://developers.openai.com/api/docs/deprecations)
* Nine skill-creator example paths and one generated pet image caused ten spurious missing-file warnings. Eighteen Figma sibling links resolve in the tree but rely on co-installation. [Example filenames](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.system/skill-creator/SKILL.md#L100) · [Generated image](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/hatch-pet/SKILL.md#L391)

The optional paid granularity follow-up was estimated at $21 with a $42 ceiling. It was not executed.

### Counts by diagnostic

| Diagnostic | Confirmed | False | Unclear | Info |
|---|---:|---:|---:|---:|
| body-too-large | 0 | 0 | 0 | 3 |
| bundle-file-unreferenced | 0 | 0 | 3 | 2 |
| checks.lint.missing | 0 | 0 | 0 | 1 |
| checks.test.missing | 0 | 0 | 0 | 1 |
| description-no-when | 0 | 3 | 0 | 0 |
| duplicate-skill | 0 | 0 | 0 | 1 |
| files.large | 0 | 0 | 0 | 1 |
| granularity-merge | 0 | 0 | 0 | 7 |
| granularity-split | 0 | 0 | 0 | 2 |
| hidden-unicode | 0 | 1 | 0 | 0 |
| install-unpinned | 9 | 0 | 2 | 0 |
| instructions.missing | 0 | 0 | 0 | 1 |
| legacy-model-id | 19 | 0 | 0 | 4 |
| link-escapes-skill | 0 | 0 | 0 | 18 |
| mirror-drift | 0 | 0 | 0 | 2 |
| name-conflict | 0 | 0 | 0 | 2 |
| path-missing | 0 | 10 | 0 | 0 |
| permission-bypass-flag | 0 | 0 | 0 | 1 |
| pipe-to-shell | 3 | 0 | 0 | 0 |
| scan-warning | 0 | 0 | 0 | 5 |
| script-lint | 0 | 0 | 0 | 6 |

### Dokimi backlog from false positives

* **Task-specific descriptions marked as missing a trigger.** Cue-word matching misses direct task descriptions. Report cue absence as an editorial hint. Accept clear alternatives such as “load before”, “ideal for” and “triggers after”; measure actual selection separately. [skills/.curated/gh-address-comments/SKILL.md](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/gh-address-comments/SKILL.md)
* **Ordinary emoji variants flagged as concealed text.** Unicode-category shortcuts reject a legitimate variation selector after some emoji bases. Recognize valid emoji base and variation-selector sequences and preserve alerts for unrelated characters. [skills/.curated/figma-generate-library/references/naming-conventions.md:216](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/figma-generate-library/references/naming-conventions.md#L216)
* **Non-input and differently based paths reported as missing.** The rule assumes every code-span path resolves at the skill root even when the sentence names a generated output, another component, or an expressly absent file. Ignore explicit output/absence contexts and honor an explicit reference base. Retain missing-input checks. [skills/.curated/hatch-pet/SKILL.md:391](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/hatch-pet/SKILL.md#L391)

The ledger records source locations and verdicts. The also_reported_by field maps repeated static-eval findings to their originals. The raw JSON retains thresholds, hint signals, packaged-file inventories and runner limits. No vendor scripts were run and no live host selection, model response or task outcome was measured.
