<!-- Built from proof/. Do not edit by hand. -->
# Google Gemini: `google-gemini/gemini-skills`

**A small catalog with 4 real findings and no false alarms.**

Scanned commit: [`c4d0c62c1240`](https://github.com/google-gemini/gemini-skills/tree/c4d0c62c1240e08a90546186bf320600ab6a039a) on `main` · scanned 2 December 2026 · 4 skill files · 6 free commands in 4 seconds · 0 model calls

Google labels this repository as not an officially supported product ([README](https://github.com/google-gemini/gemini-skills/blob/c4d0c62c1240e08a90546186bf320600ab6a039a/README.md)). Dokimi flagged 8 retired model names. All were in history notes, migration tables or legacy comparisons, so they were recorded as information, not problems.

## Numbers

| Real | False alarm | Unclear | Information or repeat |
|---:|---:|---:|---:|
| 4 | 0 | 0 | 19 |

These are occurrences, not distinct problems. A problem that repeats in several copies counts once per copy. Terms are explained in the [study README](../README.md#terms-used).

Judged flags by rule:

| Rule | Real | False | Unclear |
|---|---:|---:|---:|
| `install-unpinned` | 3 | 0 | 0 |
| `pipe-to-shell` | 1 | 0 | 0 |

## What Dokimi found

- **The CLI skill pipes an installer from the main branch into bash.** The script comes from the moving `main` branch and runs in one step.
  *Why it matters:* The installed code can change at any time, and it runs before anyone reads it.
  Source: [`skills/gemini-api-cli/SKILL.md`](https://github.com/google-gemini/gemini-skills/blob/c4d0c62c1240e08a90546186bf320600ab6a039a/skills/gemini-api-cli/SKILL.md#L16)
- **3 upgrade commands without a fixed version.** Several skills tell users to upgrade the Python SDK with `pip install -U` and no version.
  *Why it matters:* Different install dates can give different releases.
  Source: [`skills/gemini-api-dev/SKILL.md`](https://github.com/google-gemini/gemini-skills/blob/c4d0c62c1240e08a90546186bf320600ab6a039a/skills/gemini-api-dev/SKILL.md#L46)

## Where Dokimi was wrong

No flag in this repository was judged a false alarm.

## After the Dokimi fix

A fix is in progress in Dokimi. On this commit it takes the flags from 18 to 18 (0). See [false-alarms.md](../false-alarms.md).

## Proof

- [Proof folder](../proof/google-gemini__gemini-skills/): command receipts, raw JSON output and every verdict.
- [Notes](../proof/google-gemini__gemini-skills/notes.md) with source links for each verdict.
- [Every verdict](../proof/google-gemini__gemini-skills/verdicts.json) (machine-readable).
- [Exact commands](../proof/google-gemini__gemini-skills/commands.json) with exit codes and timings.
