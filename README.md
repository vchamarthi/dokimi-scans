# Dokimi evidence

**What [Dokimi](https://github.com/intel/dokimi) found when it checked the instruction files that AI coding assistants read: 14 vendor skill catalogs and 15 open-source repositories. Every result links to its proof.**

![Dokimi at a glance: 976 confirmed finding occurrences in 14 vendor skill catalogs, a real defect in 13 of 14, $0 for the scans, and 15 open-source repos checked, 12 of them also measured with a real assistant](assets/at-a-glance.svg)

## Why this matters

AI coding assistants such as Claude Code, Codex, Copilot and Cursor follow instruction files written by people:

- **skills** (`SKILL.md`), which teach one task;
- **guidance files** (`AGENTS.md`, `CLAUDE.md`), which explain a project.

These files are written once and then trusted. When one is broken, never loads, or doesn't help, nobody notices. The assistant just does worse.

Dokimi is an open-source tool that tests these files, the way a test suite tests code. New to it? Read [what Dokimi is](docs/what-is-dokimi.md) (2 minutes).

## The two studies

| Study | Question | Answer | Cost |
|---|---|---|---|
| [1. Vendor skill scans](studies/01-vendor-skill-scans/) | What do Dokimi's free checks find in big-vendor skill catalogs, and how often are they right? | **976 confirmed finding occurrences**, with a real defect in 13 of 14 catalogs. There were also 943 false alarms, so a person still judges each flag. | $0 |
| [2. External repos](studies/02-external-repos/) | Does a project's guidance actually reach the assistant, load the right skill, and improve answers? | Nested `AGENTS.md` files reached Claude Code as intended. One repo's main file never loaded, and a one-line fix is proposed. Skills often didn't load on their own. Docs didn't measurably improve answers. | About $9 reported, plus unpriced calls |

## What we found

1. **Even the biggest vendors ship broken skills.** NVIDIA's catalog had 240 links to files that don't exist. Vercel's guides had 30 broken links. One Cursor skill can't load because of a formatting mistake. → [vendor results](studies/01-vendor-skill-scans/results.md)
2. **Retired AI models are still used as defaults.** Anthropic's evaluation helper defaults to a retired model, and OpenAI's older model guide still recommends retired models. → [Anthropic](studies/01-vendor-skill-scans/vendors/anthropic.md), [OpenAI skills](studies/01-vendor-skill-scans/vendors/openai-skills.md)
3. **Install steps that can change under you are everywhere.** 12 of 14 catalogs had installs with no fixed version, or downloads piped straight into a shell. → [vendor results](studies/01-vendor-skill-scans/results.md)
4. **A guidance file can be silently ignored.** In uxlfoundation/skills, the main `AGENTS.md` reached Claude Code from 0 of 5 starting folders. A free check warned about it first, and a few cents of measurement confirmed it. The fix is one line. → [uxl-skills](studies/02-external-repos/repos/uxl-skills.md)
5. **Skills load on their own less often than authors expect.** One catalog's skills loaded for 9 of 33 requests with a small model and 25 of 33 with a larger one. Its tests named the skill in every prompt, so they couldn't catch this. → [external repos](studies/02-external-repos/)

## What it did not show

- **Dokimi raised false alarms**: 943 in the vendor scans, four in five of them from two rules. Fixes are proposed in a [draft pull request](https://github.com/vchamarthi/dokimi/pull/106) and aren't in a release yet. → [where Dokimi was wrong](studies/01-vendor-skill-scans/false-alarms.md)
- **Counts are occurrences, not a ranking.** A problem copied into five packages counts five times. Big catalogs get big numbers. → [how we judged](docs/how-we-judged.md)
- **The vendor scans checked files and didn't run an assistant.** They show defects, not how often a defect changes what an assistant does.
- **Each result is a snapshot** at one pinned commit, from early December 2026. Vendors may have fixed things since.
- **No vendor was contacted, and none reviewed this.**

## Use it yourself

| I want to… | Go to |
|---|---|
| Check my own skills on every pull request, free | [Add Dokimi to CI](add-to-ci/): one file to paste, tested on GitHub Actions |
| Repeat these studies | [Reproduce](reproduce/): exact commits, plus a script that reruns the vendor scans |
| Understand the terms | [Glossary](docs/glossary.md) |
| See the raw output behind a number | Each study's `proof/` folder |

## How this repository is organized

```
README.md                      ← you are here
docs/                          what Dokimi is, how findings were judged, glossary
studies/
  01-vendor-skill-scans/       README → results → one page per vendor → proof/
  02-external-repos/           README → results → one page per repo → proof/
add-to-ci/                     paste-ready GitHub Actions template for the free scan
reproduce/                     pinned commits and rerun instructions
site/index.html                one-page visual summary (download and open in a browser)
```

Each study's pages are generated from its proof files by the script in its `tools/` folder, so the numbers aren't typed by hand.

## About the content

- This repository is licensed under the [Apache License 2.0](LICENSE). That covers its own text, scripts and results.

- Skill excerpts and file names quoted here belong to their owners. Links point to each vendor's own repository at the scanned commit.
- The measured assistant was Claude Code 2.1.333, with the Haiku and Sonnet models. Dokimi versions are pinned in [reproduce/pins.json](reproduce/pins.json).
