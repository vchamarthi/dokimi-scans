# openai/plugins

Pinned public main [981b02c0c44058b595f3b4180002c3ae3c806d40](https://github.com/openai/plugins/tree/981b02c0c44058b595f3b4180002c3ae3c806d40). 541 tracked SKILL.md files.

README.md describes curated, separately installable plugin examples. A root scan can see skills that one installation never offers together. There are 540 SKILL.md files under plugins/ and one under .agents/. Some paths belong to generated project templates.

[Source README](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/README.md)

## Static review

191 substantiated findings, 109 false positives, 55 unresolved judgments and 2113 informational rows. One raw diagnostic counts once. One skill or repeated example can contribute several. A floating install can resolve to different releases on fresh installations. Size limits, pairwise merge suggestions, scoped absence and standalone portability observations are excluded from defect totals.

* The packaged Mixpanel setup points to two missing guides. Its sibling skill contains scripts and no references directory. [Setup line 175](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/mixpanel-headless/skills/setup/SKILL.md#L175)
* Of 604 standalone-portability warnings, 602 targets ship in the same installable plugin. The other two are the missing Mixpanel guides. [Package layout](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/README.md#L5)
* A 1,071-character description exceeds the 1,024-character limit. Separately, 49 declared names differ from their own folder names. Client rejection was not tested. [Twilio entry](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/twilio-developer-kit/skills/twilio-enterprise-knowledge/SKILL.md#L3) · [Specification](https://agentskills.io/specification)
* The catalog produced 1,027 untested merge/split suggestions. Static eval also flags seven duplicate identities across separately packaged skills. Repository-wide indexing gives no evidence those skills conflict in an installation.

The optional paid granularity follow-up was estimated at $392 with a $784 ceiling. The paid follow-up was not executed.

The clean pinned rerun reproduced the same catalog diagnostics, repo scan claims, inspection findings, budget inventory, package formats, merge/split hints and static eval subjects.

### Counts by diagnostic

| Diagnostic | Confirmed | False | Unclear | Info |
|---|---:|---:|---:|---:|
| allowed-tools-unknown | 0 | 0 | 0 | 6 |
| allowed-tools-unrestricted-bash | 0 | 0 | 0 | 5 |
| body-too-large | 0 | 0 | 0 | 45 |
| bundle-file-unchecked | 0 | 0 | 0 | 3 |
| bundle-file-unreferenced | 0 | 0 | 20 | 35 |
| checks.lint.missing | 0 | 0 | 0 | 1 |
| description-near-duplicate | 0 | 0 | 0 | 54 |
| description-no-when | 0 | 78 | 10 | 0 |
| description-too-long | 1 | 0 | 0 | 0 |
| duplicate-skill | 0 | 0 | 0 | 7 |
| files.large | 0 | 0 | 0 | 74 |
| format-problem | 0 | 0 | 0 | 50 |
| frontmatter-unknown-key | 0 | 0 | 0 | 18 |
| granularity-merge | 0 | 0 | 0 | 1021 |
| granularity-split | 0 | 0 | 0 | 6 |
| hidden-unicode | 0 | 2 | 0 | 0 |
| identifier | 0 | 0 | 0 | 2 |
| install-unpinned | 102 | 3 | 25 | 0 |
| instructions.missing | 0 | 0 | 0 | 1 |
| legacy-model-id | 20 | 1 | 0 | 3 |
| link-escapes-skill | 2 | 0 | 0 | 215 |
| link-missing | 4 | 9 | 0 | 0 |
| name-conflict | 0 | 0 | 0 | 10 |
| name-format | 1 | 0 | 0 | 0 |
| name-mismatch | 49 | 0 | 0 | 0 |
| path | 0 | 0 | 0 | 20 |
| path-escapes-skill | 0 | 0 | 0 | 387 |
| path-missing | 3 | 16 | 0 | 0 |
| pipe-to-shell | 9 | 0 | 0 | 1 |
| scan-warning | 0 | 0 | 0 | 3 |
| script-lint | 0 | 0 | 0 | 74 |
| similar-skills-exist | 0 | 0 | 0 | 72 |

### Dokimi backlog from false positives

* **Task-specific descriptions marked as missing a trigger.** Cue-word matching misses direct task descriptions. Report cue absence as an editorial hint. Accept clear alternatives such as “load before”, “ideal for” and “triggers after”; measure actual selection separately. [plugins/cloudflare/skills/wrangler/SKILL.md](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/cloudflare/skills/wrangler/SKILL.md)
* **Ordinary emoji variants flagged as concealed text.** Unicode-category shortcuts reject a legitimate variation selector after some emoji bases. Recognize valid emoji base and variation-selector sequences and preserve alerts for unrelated characters. [plugins/coderabbit/skills/coderabbit-review/SKILL.md:77](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/coderabbit/skills/coderabbit-review/SKILL.md#L77)
* **Parser invents package names.** Shell extraction treats a Python keyword argument or a directory passed to --prefix as a dependency. Tokenize the shell segment in its containing language and honor option arity. [plugins/expo/skills/expo-cicd-workflows/SKILL.md:82](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/expo/skills/expo-cicd-workflows/SKILL.md#L82)
* **Model name matches unrelated source text.** A token search can mistake JavaScript variables and historical migration text for model selection. Distinguish active examples, historical documentation, and unrelated identifiers. [plugins/hyperframes/skills/hyperframes/scripts/animation-map.mjs:240](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/hyperframes/skills/hyperframes/scripts/animation-map.mjs#L240)
* **Examples or typed declarations treated as documents.** Markdown-style matching interprets templates and TypeScript index/mapped signatures as real links. Respect code-block boundaries and distinguish explicit example contexts from file claims. [plugins/shopify/skills/shopify-hydrogen/SKILL.md:573](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/shopify/skills/shopify-hydrogen/SKILL.md#L573)
* **Non-input and differently based paths reported as missing.** The rule assumes every code-span path resolves at the skill root even when the sentence names a generated output, another component, or an expressly absent file. Ignore explicit output/absence contexts and honor an explicit reference base. Retain missing-input checks. [plugins/build-macos-apps/skills/swiftui-patterns/SKILL.md:24](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/build-macos-apps/skills/swiftui-patterns/SKILL.md#L24)

The ledger records source locations and verdicts. The also_reported_by field maps repeated static-eval findings to their originals. The raw JSON retains thresholds, hint signals, packaged-file inventories and runner limits. No vendor scripts were run and no live host selection, model response or task outcome was measured.
