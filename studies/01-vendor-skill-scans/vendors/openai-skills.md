<!-- Built from proof/. Do not edit by hand. -->
# OpenAI (skills, deprecated): `openai/skills`

**A deprecated catalog that still ships out-of-date model advice.**

Scanned commit: [`49f948faa925`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431) on `main` · scanned 2 December 2026 · 44 skill files · 6 free commands in 14 seconds · 0 model calls

The README marks this catalog as deprecated and points to the plugins catalog ([README](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/README.md#L1)). Treat the findings as a snapshot of what older installs still contain.

## Numbers

| Real | False alarm | Unclear | Information or repeat |
|---:|---:|---:|---:|
| 31 | 14 | 5 | 57 |

These are occurrences, not distinct problems. A problem that repeats in several copies counts once per copy. Terms are explained in the [study README](../README.md#terms-used).

Judged flags by rule:

| Rule | Real | False | Unclear |
|---|---:|---:|---:|
| `legacy-model-id` | 19 | 0 | 0 |
| `install-unpinned` | 9 | 0 | 2 |
| `path-missing` | 0 | 10 | 0 |
| `bundle-file-unreferenced` | 0 | 0 | 3 |
| `description-no-when` | 0 | 3 | 0 |
| `pipe-to-shell` | 3 | 0 | 0 |
| `hidden-unicode` | 0 | 1 | 0 |

## What Dokimi found

- **19 mentions of retired models as current advice.** The model guide lists retired models under its current recommendations. The same guide also ships in a second folder, so the problem appears in both ([other copy](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.system/openai-docs/references/latest-model.md#L16)).
  *Why it matters:* An assistant that reads this guide can suggest models that no longer work.
  Source: [`skills/.curated/openai-docs/references/latest-model.md`](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/openai-docs/references/latest-model.md#L16)
- **3 instructions that pipe a download straight into a shell.** The Sentry skill installs its CLI by piping a downloaded script into bash.
  *Why it matters:* The script runs before anyone can read it.
  Source: [`skills/.curated/sentry/SKILL.md`](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/sentry/SKILL.md#L18)
- **9 install commands without a fixed version.** For example, the PDF skill installs its Python packages with no versions.
  *Why it matters:* Different install dates can give different releases.
  Source: [`skills/.curated/pdf/SKILL.md`](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/pdf/SKILL.md#L32)

## Where Dokimi was wrong

- **10 "missing file" warnings.** The skill-creator guide lists made-up example file names to show authors how to lay out their own skill. Another warning named an image that the skill tells the assistant to generate.
  Source: [`skills/.system/skill-creator/SKILL.md`](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.system/skill-creator/SKILL.md#L100)
- **1 "hidden character" warning.** A normal emoji display marker, not hidden text.
  Source: [`skills/.curated/figma-generate-library/references/naming-conventions.md`](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/figma-generate-library/references/naming-conventions.md#L216)
- **3 "description does not say when to use it" warnings.** The descriptions state a specific task without the trigger phrases Dokimi expects.
  Source: [`skills/.curated/gh-address-comments/SKILL.md`](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/gh-address-comments/SKILL.md)

## After the Dokimi fix

A fix is in progress in Dokimi. On this commit it takes the flags from 92 to 91 (-1). See [false-alarms.md](../false-alarms.md).

| Rule | Change |
|---|---:|
| `hidden-unicode` | -1 |

## Proof

- [Proof folder](../proof/openai__skills/): command receipts, raw JSON output and every verdict.
- [Notes](../proof/openai__skills/notes.md) with source links for each verdict.
- [Every verdict](../proof/openai__skills/verdicts.json) (machine-readable).
- [Exact commands](../proof/openai__skills/commands.json) with exit codes and timings.
