<!-- Built from proof/. Do not edit by hand. -->
# Cloudflare: `cloudflare/skills`

**Few real problems. Dokimi's false alarms outnumbered them.**

Scanned commit: [`2487fd59c1c1`](https://github.com/cloudflare/skills/tree/2487fd59c1c1dea517350e38d0a80ec13e03ee30) on `main` · scanned 2 December 2026 · 24 skill files · 6 free commands in 6 seconds · 0 model calls

Cloudflare documents both whole-plugin and single-skill installs ([README](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/README.md#L3-L7)). Some links between skills work in the full plugin but break if one folder is copied alone. Those were recorded as information, with that caveat noted in the ledger.

## Numbers

| Real | False alarm | Unclear | Information or repeat |
|---:|---:|---:|---:|
| 4 | 17 | 9 | 85 |

These are occurrences, not distinct problems. A problem that repeats in several copies counts once per copy. Terms are explained in the [study README](../README.md#terms-used).

Judged flags by rule:

| Rule | Real | False | Unclear |
|---|---:|---:|---:|
| `description-no-when` | 0 | 11 | 0 |
| `install-unpinned` | 4 | 2 | 3 |
| `description-near-duplicate` | 0 | 0 | 6 |
| `checks.lint.missing` | 0 | 1 | 0 |
| `checks.test.runner-unknown` | 0 | 1 | 0 |
| `path-missing` | 0 | 1 | 0 |
| `pipe-to-shell` | 0 | 1 | 0 |

## What Dokimi found

- **The Agents SDK skill installs packages without versions.** The install block names the packages but no versions.
  *Why it matters:* Different install dates can give different releases.
  Source: [`skills/agents-sdk/SKILL.md`](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/skills/agents-sdk/SKILL.md#L81-L86)
- **The CLI skill installs the CLI globally without a version.** A global install with no version.
  *Why it matters:* As above, and a global install affects other projects on the machine.
  Source: [`skills/cf-cli/SKILL.md`](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/skills/cf-cli/SKILL.md#L34)
- **The Next.js skill pulls other skills from a moving source.** It bootstraps upstream skills with neither the installer version nor the source revision fixed.
  *Why it matters:* What gets installed can change without any change here.
  Source: [`skills/nextjs-on-cloudflare/SKILL.md`](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/skills/nextjs-on-cloudflare/SKILL.md#L24)

## Where Dokimi was wrong

- **11 "description does not say when to use it" warnings.** Descriptions such as "Build, debug, or review Cloudflare Agents SDK applications" name a clear task.
  Source: [`skills/agents-sdk/SKILL.md`](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/skills/agents-sdk/SKILL.md)
- **A JSON reply mistaken for downloaded code.** The skill pipes an API reply into a fixed Python one-liner that only parses it. The download is data, not a program.
  Source: [`skills/turnstile-spin/SKILL.md`](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/skills/turnstile-spin/SKILL.md#L258-L262)
- **A reference to another skill's file.** The guide says the file belongs to the Agents SDK skill, and it is there ([file](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/skills/agents-sdk/references/mcp.md)). Dokimi looked in the wrong folder.
  Source: [`skills/cloudflare/SKILL.md`](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/skills/cloudflare/SKILL.md#L77)
- **"No lint check" warning.** CI runs a custom reference checker and a Semgrep scan. Dokimi did not recognize them.
  Source: [Workflow](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/.github/workflows/references-check.yml#L19-L21)

## After the Dokimi fix

A fix is in progress in Dokimi. On this commit it takes the flags from 44 to 42 (-2). See [false-alarms.md](../false-alarms.md).

| Rule | Change |
|---|---:|
| `checks.test.runner-unknown` | -1 |
| `checks.typecheck.missing` | +1 |
| `path-missing` | -1 |
| `pipe-to-shell` | -1 |

## Proof

- [Proof folder](../proof/cloudflare__skills/): command receipts, raw JSON output and every verdict.
- [Notes](../proof/cloudflare__skills/notes.md) with source links for each verdict.
- [Every verdict](../proof/cloudflare__skills/verdicts.json) (machine-readable).
- [Exact commands](../proof/cloudflare__skills/commands.json) with exit codes and timings.
