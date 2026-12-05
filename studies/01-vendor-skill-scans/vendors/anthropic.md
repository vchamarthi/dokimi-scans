<!-- Built from proof/. Do not edit by hand. -->
# Anthropic: `anthropics/skills`

**Few problems. The most useful one is a retired model set as a program default.**

Scanned commit: [`6e83444fface`](https://github.com/anthropics/skills/tree/6e83444ffacecd38b93d1be8381967de84a427f6) on `main` · scanned 2 December 2026 · 20 skill files · 6 free commands in 17 seconds · 0 model calls

The README describes the skills as examples plus one starter template ([README](https://github.com/anthropics/skills/blob/6e83444ffacecd38b93d1be8381967de84a427f6/README.md)). Most retired-model mentions Dokimi flagged (36) were in history notes, migration guides or example metadata, where naming an old model is expected. Those were recorded as information, not problems.

## Numbers

| Real | False alarm | Unclear | Information or repeat |
|---:|---:|---:|---:|
| 11 | 3 | 1 | 96 |

These are occurrences, not distinct problems. A problem that repeats in several copies counts once per copy. Terms are explained in the [study README](../README.md#terms-used).

Judged flags by rule:

| Rule | Real | False | Unclear |
|---|---:|---:|---:|
| `install-unpinned` | 7 | 0 | 0 |
| `legacy-model-id` | 3 | 0 | 0 |
| `bundle-file-unreferenced` | 0 | 1 | 1 |
| `description-no-when` | 0 | 2 | 0 |
| `description-too-long` | 1 | 0 | 0 |

## What Dokimi found

- **The MCP evaluation helper defaults to a retired model.** The evaluation script uses a retired Claude 3.7 Sonnet model when no model is given. Its documented command line also passes a retired model ([example](https://github.com/anthropics/skills/blob/6e83444ffacecd38b93d1be8381967de84a427f6/skills/mcp-builder/scripts/evaluation.py#L318)).
  *Why it matters:* A default is what runs when nobody thinks about it. Anyone who runs the helper as documented can get a failed call.
  Source: [`skills/mcp-builder/scripts/evaluation.py`](https://github.com/anthropics/skills/blob/6e83444ffacecd38b93d1be8381967de84a427f6/skills/mcp-builder/scripts/evaluation.py#L223)
- **A description is longer than the format allows.** The Claude API skill's description is longer than the open Agent Skills format's character limit.
  *Why it matters:* Tools that enforce the limit may cut the description or reject the skill.
  Source: [`skills/claude-api/SKILL.md`](https://github.com/anthropics/skills/blob/6e83444ffacecd38b93d1be8381967de84a427f6/skills/claude-api/SKILL.md#L3)
- **7 install commands without a fixed version.** For example, the MCP builder runs a migration tool tagged `@latest`.
  *Why it matters:* The command can behave differently from one week to the next.
  Source: [`skills/mcp-builder/SKILL.md`](https://github.com/anthropics/skills/blob/6e83444ffacecd38b93d1be8381967de84a427f6/skills/mcp-builder/SKILL.md#L64)

## Where Dokimi was wrong

- **Font license files called "unused".** The skill points to its font folder, and the license notices travel with the fonts. Removing them would drop the licenses.
  Source: [`skills/canvas-design/SKILL.md`](https://github.com/anthropics/skills/blob/6e83444ffacecd38b93d1be8381967de84a427f6/skills/canvas-design/SKILL.md#L108)
- **2 "description does not say when to use it" warnings.** The descriptions use clear cues such as "ideal for" that Dokimi's phrase list did not include.
  Source: [`skills/theme-factory/SKILL.md`](https://github.com/anthropics/skills/blob/6e83444ffacecd38b93d1be8381967de84a427f6/skills/theme-factory/SKILL.md)

## After the Dokimi fix

A fix is in progress in Dokimi. On this commit it takes the flags from 104 to 104 (0). See [false-alarms.md](../false-alarms.md).

## Proof

- [Proof folder](../proof/anthropics__skills/): command receipts, raw JSON output and every verdict.
- [Notes](../proof/anthropics__skills/notes.md) with source links for each verdict.
- [Every verdict](../proof/anthropics__skills/verdicts.json) (machine-readable).
- [Exact commands](../proof/anthropics__skills/commands.json) with exit codes and timings.
