<!-- Built from proof/. Do not edit by hand. -->
# GitHub (lever): `github/lever`

**No confirmed problems. Of 23 judged flags, 22 were false alarms and 1 was unclear.**

Scanned commit: [`a0acf31d730d`](https://github.com/github/lever/tree/a0acf31d730d90248c30237225442bdd991f17b2) on `main` · scanned 2 December 2026 · 16 skill files · 6 free commands in 4 seconds · 0 model calls

The README tells users to copy the skills, docs, templates and configuration together ([README](https://github.com/github/lever/blob/a0acf31d730d90248c30237225442bdd991f17b2/README.md#L105-L113)). In that documented layout, every link between skills works.

## Numbers

| Real | False alarm | Unclear | Information or repeat |
|---:|---:|---:|---:|
| 0 | 22 | 1 | 120 |

These are occurrences, not distinct problems. A problem that repeats in several copies counts once per copy. Terms are explained in the [study README](../README.md#terms-used).

Judged flags by rule:

| Rule | Real | False | Unclear |
|---|---:|---:|---:|
| `path-missing` | 0 | 16 | 1 |
| `description-no-when` | 0 | 5 | 0 |
| `script-lint` | 0 | 1 | 0 |

## What Dokimi found

No flag in this repository was confirmed as a real problem.

## Where Dokimi was wrong

- **16 "missing file" warnings on working links.** The text `templates/ledger.md` is the visible label of a Markdown link that points to `../../templates/ledger.md`. The link works ([target](https://github.com/github/lever/blob/a0acf31d730d90248c30237225442bdd991f17b2/templates/ledger.md)). Dokimi checked the label instead of the link.
  Source: [`skills/autonomous-delivery/SKILL.md`](https://github.com/github/lever/blob/a0acf31d730d90248c30237225442bdd991f17b2/skills/autonomous-delivery/SKILL.md#L39)
- **5 "description does not say when to use it" warnings.** The descriptions name the slash command and the requests that start the skill.
  Source: [`skills/experiment-arms/SKILL.md`](https://github.com/github/lever/blob/a0acf31d730d90248c30237225442bdd991f17b2/skills/experiment-arms/SKILL.md#L4)
- **An SQL warning on a safe query.** The column names come from fixed constants and the date is passed as a parameter.
  Source: [`skills/prompt-mirror/scripts/mine_sessions.py`](https://github.com/github/lever/blob/a0acf31d730d90248c30237225442bdd991f17b2/skills/prompt-mirror/scripts/mine_sessions.py#L373)

Unclear:

- **A bare template path.** The file ships at the plugin root, but the guide does not say which folder the path is relative to.
  Source: [`skills/autonomy-dial/SKILL.md`](https://github.com/github/lever/blob/a0acf31d730d90248c30237225442bdd991f17b2/skills/autonomy-dial/SKILL.md#L84)

## After the Dokimi fix

A fix is in progress in Dokimi. On this commit it takes the flags from 138 to 120 (-18). See [false-alarms.md](../false-alarms.md).

| Rule | Change |
|---|---:|
| `description-no-when` | -5 |
| `path-missing` | -13 |

## Proof

- [Proof folder](../proof/github__lever/): command receipts, raw JSON output and every verdict.
- [Notes](../proof/github__lever/notes.md) with source links for each verdict.
- [Every verdict](../proof/github__lever/verdicts.json) (machine-readable).
- [Exact commands](../proof/github__lever/commands.json) with exit codes and timings.
