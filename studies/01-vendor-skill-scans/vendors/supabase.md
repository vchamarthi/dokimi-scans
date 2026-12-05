<!-- Built from proof/. Do not edit by hand. -->
# Supabase: `supabase/agent-skills`

**1 real finding and no false alarms.**

Scanned commit: [`c9be0e931b79`](https://github.com/supabase/agent-skills/tree/c9be0e931b7930f7d02126d04774d904c381e7d7) on `main` · scanned 2 December 2026 · 2 skill files · 6 free commands in 3 seconds · 0 model calls

The repository has 2 skills. Its root CLAUDE.md is a link to AGENTS.md, so assistants that read either file get the same guide.

## Numbers

| Real | False alarm | Unclear | Information or repeat |
|---:|---:|---:|---:|
| 1 | 0 | 0 | 10 |

These are occurrences, not distinct problems. A problem that repeats in several copies counts once per copy. Terms are explained in the [study README](../README.md#terms-used).

Judged flags by rule:

| Rule | Real | False | Unclear |
|---|---:|---:|---:|
| `link` | 1 | 0 | 0 |

## What Dokimi found

- **A link to a contributor's own computer.** The prerequisites link to the Node version file using an absolute path on one person's machine. The file the link means is tracked at the repository root, and CI reads that one ([CI step](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/.github/workflows/ci.yml#L18-L21)).
  *Why it matters:* The link is broken for everyone else who clones the repository.
  Source: [`AGENTS.md`](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/AGENTS.md#L10)

## Where Dokimi was wrong

No flag in this repository was judged a false alarm.

## After the Dokimi fix

A fix is in progress in Dokimi. On this commit it takes the flags from 11 to 11 (0). See [false-alarms.md](../false-alarms.md).

## Proof

- [Proof folder](../proof/supabase__agent-skills/): command receipts, raw JSON output and every verdict.
- [Notes](../proof/supabase__agent-skills/notes.md) with source links for each verdict.
- [Every verdict](../proof/supabase__agent-skills/verdicts.json) (machine-readable).
- [Exact commands](../proof/supabase__agent-skills/commands.json) with exit codes and timings.
