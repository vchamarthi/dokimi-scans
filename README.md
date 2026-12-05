# Dokimi evidence

**What [Dokimi](https://github.com/intel/dokimi) found in the instruction files AI coding assistants read: 14 vendor skill catalogs and 15 open-source repositories. Every number links to its proof.**

![Dokimi at a glance: 976 confirmed finding occurrences in 14 vendor skill catalogs, a real defect in 13 of 14, $0 for the scans, and 15 open-source repos checked, 12 of them also measured with a real assistant](assets/at-a-glance.svg)

AI coding assistants follow files written by people: **skills** (`SKILL.md`) and **guidance** (`AGENTS.md`, `CLAUDE.md`). When one is broken or never loads, nobody notices, and the assistant just does worse. Dokimi tests these files the way a test suite tests code. → [What is Dokimi?](docs/what-is-dokimi.md)

## How it works

![How it works: the files, six free Dokimi checks with no AI model, a person judges every flag, proof with links; optionally, paid measurement with a real assistant](assets/how-it-works.svg)

→ [How each flag was judged](docs/how-we-judged.md)

## Study 1 · Vendor skill scans

![Four kinds of real problem: broken links in 4 of 14 repositories, installs that can change in 12 of 14, retired AI models in 4 of 14, broken skill format in 6 of 14](assets/finding-types.svg)

![What a person found behind each flag, per vendor](assets/vendor-verdicts.svg)

![Dokimi was right about half the time: 976 real, 943 false alarms, 107 unclear; two rules caused 765 false alarms; fixes cut flags from 5,036 to 4,502](assets/signal-noise.svg)

→ [Study overview](studies/01-vendor-skill-scans/) · [All 14 vendors](studies/01-vendor-skill-scans/results.md) · [Where Dokimi was wrong](studies/01-vendor-skill-scans/false-alarms.md)

## Study 2 · External repos

![Guidance reach, skill loading and docs as context across 15 external repos](assets/external-repos.svg)

→ [Study overview](studies/02-external-repos/) · [All 15 repos](studies/02-external-repos/results.md) · [What it found wrong in Dokimi](studies/02-external-repos/dokimi-improvements.md)

## Read with care

| | |
|---|---|
| **Occurrences, not a ranking** | A problem copied into five packages counts five times. Big catalogs get big numbers. |
| **Files, not behaviour** | The vendor scans didn't run an assistant. They show defects, not how often a defect changes what an assistant does. |
| **A snapshot** | Each repository is shown at one pinned commit, from early December 2026. Vendors may have fixed things since. |
| **Not reviewed by vendors** | No vendor was contacted. "Confirmed" means a person checked the flag against the file. |

## Use it yourself

| I want to… | Go to |
|---|---|
| Check my skills on every pull request, free | [Add Dokimi to CI](add-to-ci/): one file to paste, tested on GitHub Actions |
| Repeat these studies | [Reproduce](reproduce/): pinned commits and a rerun script |
| Look up a term | [Glossary](docs/glossary.md) |
| See the raw output behind a number | Each study's `proof/` folder |

## What's where

```
docs/                          what Dokimi is, how findings were judged, glossary
studies/
  01-vendor-skill-scans/       README → results → one page per vendor → proof/
  02-external-repos/           README → results → one page per repo → proof/
add-to-ci/                     paste-ready GitHub Actions template for the free scan
reproduce/                     pinned commits and rerun instructions
assets/                        these infographics and the script that draws them
site/index.html                one-page visual summary (download and open in a browser)
```

Study pages are generated from the proof files by scripts, so their numbers aren't typed by hand. The infographics are drawn by a script from the same ledgers and pages.

## About the content

- This repository is licensed under the [Apache License 2.0](LICENSE). That covers its own text, scripts and results.
- Skill excerpts and file names quoted here belong to their owners. Links point to each vendor's own repository at the scanned commit.
- The assistant measured was Claude Code 2.1.333, with the Haiku and Sonnet models. Dokimi versions are pinned in [reproduce/pins.json](reproduce/pins.json).
