<!-- Built from proof/. Do not edit by hand. -->
# Cursor: `cursor/plugins`

**A small number of precise, fixable packaging errors.**

Scanned commit: [`2d63484fd8cf`](https://github.com/cursor/plugins/tree/2d63484fd8cfee92618c79d2131d5e53822cb40f) on `main` · scanned 2 December 2026 · 175 skill files · 6 free commands in 15 seconds · 0 model calls

The marketplace mixes first-party and third-party plugins. One plugin family generates adapted copies of its skills for other assistants, so differences between those copies are expected ([generation notes](https://github.com/cursor/plugins/blob/2d63484fd8cfee92618c79d2131d5e53822cb40f/pstack/README.md#L30)).

## Numbers

| Real | False alarm | Unclear | Information or repeat |
|---:|---:|---:|---:|
| 9 | 16 | 2 | 323 |

These are occurrences, not distinct problems. A problem that repeats in several copies counts once per copy. Terms are explained in the [study README](../README.md#terms-used).

Judged flags by rule:

| Rule | Real | False | Unclear |
|---|---:|---:|---:|
| `description-no-when` | 0 | 16 | 0 |
| `bundle-file-unreferenced` | 0 | 0 | 2 |
| `name-format` | 2 | 0 | 0 |
| `name-mismatch` | 2 | 0 | 0 |
| `pipe-to-shell` | 2 | 0 | 0 |
| `description-too-long` | 1 | 0 | 0 |
| `frontmatter-parse` | 1 | 0 | 0 |
| `install-unpinned` | 1 | 0 | 0 |

## What Dokimi found

- **A skill that cannot be read.** The description contains a colon followed by a space and is not in quotes. That makes the frontmatter invalid YAML.
  *Why it matters:* A tool that reads the frontmatter strictly will fail to load the skill at all. The fix is one pair of quotes.
  Source: [`agent-compatibility/skills/check-agent-compatibility/SKILL.md`](https://github.com/cursor/plugins/blob/2d63484fd8cfee92618c79d2131d5e53822cb40f/agent-compatibility/skills/check-agent-compatibility/SKILL.md#L3)
- **2 third-party skills with names that break the format.** The X plugin's skills use names like `X MCP guide`, with spaces and capitals, which also differ from their folder names.
  *Why it matters:* The open Agent Skills format requires lowercase names with hyphens that match the folder.
  Source: [`third_party/x/skills/x-api-mcp-guide/SKILL.md`](https://github.com/cursor/plugins/blob/2d63484fd8cfee92618c79d2131d5e53822cb40f/third_party/x/skills/x-api-mcp-guide/SKILL.md#L2)
- **A description is longer than the format allows.** The Cursor SDK skill's description is over the character limit.
  *Why it matters:* Tools that enforce the limit may cut or reject it.
  Source: [`cursor-sdk/skills/cursor-sdk/SKILL.md`](https://github.com/cursor/plugins/blob/2d63484fd8cfee92618c79d2131d5e53822cb40f/cursor-sdk/skills/cursor-sdk/SKILL.md#L3)
- **2 instructions that pipe a download into a root shell.** The bot UI skill installs Tailscale by piping a download into `sudo sh`. The same line appears in a generated copy.
  *Why it matters:* Downloaded code runs with administrator rights before anyone reads it.
  Source: [`pstack/skills/make-bot-ui/SKILL.md`](https://github.com/cursor/plugins/blob/2d63484fd8cfee92618c79d2131d5e53822cb40f/pstack/skills/make-bot-ui/SKILL.md#L89)

## Where Dokimi was wrong

- **16 "description does not say when to use it" warnings.** Every false alarm in this repository came from this one rule. The descriptions name a specific task.
  Source: [`cursor-team-kit/skills/check-compiler-errors/SKILL.md`](https://github.com/cursor/plugins/blob/2d63484fd8cfee92618c79d2131d5e53822cb40f/cursor-team-kit/skills/check-compiler-errors/SKILL.md)

## After the Dokimi fix

A fix is in progress in Dokimi. On this commit it takes the flags from 272 to 272 (0). See [false-alarms.md](../false-alarms.md).

## Proof

- [Proof folder](../proof/cursor__plugins/): command receipts, raw JSON output and every verdict.
- [Notes](../proof/cursor__plugins/notes.md) with source links for each verdict.
- [Every verdict](../proof/cursor__plugins/verdicts.json) (machine-readable).
- [Exact commands](../proof/cursor__plugins/commands.json) with exit codes and timings.
