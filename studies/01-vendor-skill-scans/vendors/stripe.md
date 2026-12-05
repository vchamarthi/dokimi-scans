<!-- Built from proof/. Do not edit by hand. -->
# Stripe: `stripe/ai`

**28 confirmed occurrences that come from just 4 instructions, each shipped 7 times.**

Scanned commit: [`18b34650dd46`](https://github.com/stripe/ai/tree/18b34650dd46dfe366d6c07e8f6eaad4f41ed8f8) on `main` · scanned 2 December 2026 · 77 skill files · 6 free commands in 13 seconds · 0 model calls

Stripe keeps one source copy of each skill and publishes identical copies for several assistant platforms ([README](https://github.com/stripe/ai/blob/18b34650dd46dfe366d6c07e8f6eaad4f41ed8f8/skills/README.md#L12)). Dokimi scans all copies, so one instruction becomes one finding per copy. Count the source instructions before planning repair work.

## Numbers

| Real | False alarm | Unclear | Information or repeat |
|---:|---:|---:|---:|
| 28 | 8 | 0 | 345 |

These are occurrences, not distinct problems. A problem that repeats in several copies counts once per copy. Terms are explained in the [study README](../README.md#terms-used).

Judged flags by rule:

| Rule | Real | False | Unclear |
|---|---:|---:|---:|
| `install-unpinned` | 14 | 0 | 0 |
| `pipe-to-shell` | 14 | 0 | 0 |
| `description-no-when` | 0 | 7 | 0 |
| `checks.test.runner-unknown` | 0 | 1 | 0 |

## What Dokimi found

- **The directory skill pipes the CLI installer into a shell.** It downloads Stripe's own installer and runs it in one step.
  *Why it matters:* The installer is first-party, but it runs before anyone can read it, and the instruction does not check what was downloaded.
  Source: [`skills/stripe-directory/SKILL.md`](https://github.com/stripe/ai/blob/18b34650dd46dfe366d6c07e8f6eaad4f41ed8f8/skills/stripe-directory/SKILL.md#L55)
- **The projects skill does the same.** Same pattern, same installer.
  *Why it matters:* As above.
  Source: [`skills/stripe-projects/SKILL.md`](https://github.com/stripe/ai/blob/18b34650dd46dfe366d6c07e8f6eaad4f41ed8f8/skills/stripe-projects/SKILL.md#L65)
- **The dashboard skill installs a charts package with no version.** It says `npm install @stripe/charts` without a version.
  *Why it matters:* Different install dates can give different releases.
  Source: [`skills/stripe-bfcm-dashboard/SKILL.md`](https://github.com/stripe/ai/blob/18b34650dd46dfe366d6c07e8f6eaad4f41ed8f8/skills/stripe-bfcm-dashboard/SKILL.md#L28)
- **The planner installs the Stripe CLI globally with no version.** When the CLI is missing, the skill installs it globally without a version.
  *Why it matters:* As above, and a global install also changes the user's machine for other projects.
  Source: [`skills/stripe-implementation-planner/SKILL.md`](https://github.com/stripe/ai/blob/18b34650dd46dfe366d6c07e8f6eaad4f41ed8f8/skills/stripe-implementation-planner/SKILL.md#L64)

## Where Dokimi was wrong

- **7 "description does not say when to use it" warnings.** The description lists concrete example requests. That is a clear signal of when to use it, but not one Dokimi recognized.
  Source: [`skills/stripe-directory/SKILL.md`](https://github.com/stripe/ai/blob/18b34650dd46dfe366d6c07e8f6eaad4f41ed8f8/skills/stripe-directory/SKILL.md)
- **"Unknown test runner" warning.** The test files import Node's built-in test runner. Dokimi did not look inside them.
  Source: [Test file](https://github.com/stripe/ai/blob/18b34650dd46dfe366d6c07e8f6eaad4f41ed8f8/tests/providers/claude/plugin/scripts/cli.test.mjs#L1-L17)

## After the Dokimi fix

A fix is in progress in Dokimi. On this commit it takes the flags from 118 to 118 (0). See [false-alarms.md](../false-alarms.md).

| Rule | Change |
|---|---:|
| `checks.test.runner-unknown` | -1 |
| `checks.typecheck.missing` | +1 |

## Proof

- [Proof folder](../proof/stripe__ai/): command receipts, raw JSON output and every verdict.
- [Notes](../proof/stripe__ai/notes.md) with source links for each verdict.
- [Every verdict](../proof/stripe__ai/verdicts.json) (machine-readable).
- [Exact commands](../proof/stripe__ai/commands.json) with exit codes and timings.
