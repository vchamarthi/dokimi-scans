<!-- Built from proof/. Do not edit by hand. -->
# Results by repository

Each row is one public repository, scanned at the commit shown. Counts are finding occurrences: one flag at one place. A finding that repeats in several packaged copies is counted once per copy. **Real** means a person confirmed the problem in the source. **False** means the source showed Dokimi was wrong. **Unclear** means the source alone could not settle it. A further 6,639 rows were information or repeats and are not counted here. See the [README](README.md) for what the terms mean and what the numbers cannot tell you.

| Vendor | Repository at scanned commit | Skill files | Real | False | Unclear | What stood out | Details |
|---|---|---:|---:|---:|---:|---|---|
| NVIDIA | [NVIDIA/skills @ `04129ae3`](https://github.com/NVIDIA/skills/tree/04129ae32f6e67b5ef60a03920cc9ce7745193ef) | 657 | 636 | 710 | 30 | Links to files that are not in the catalog, and license fields that differ between copies of the same skill. | [NVIDIA page](vendors/nvidia.md) · [proof](proof/NVIDIA__skills/) |
| OpenAI (plugins) | [openai/plugins @ `981b02c0`](https://github.com/openai/plugins/tree/981b02c0c44058b595f3b4180002c3ae3c806d40) | 541 | 191 | 109 | 55 | 2 missing Mixpanel guides, floating installs and retired model names; most cross-folder links were fine. | [OpenAI (plugins) page](vendors/openai-plugins.md) · [proof](proof/openai__plugins/) |
| OpenAI (skills, deprecated) | [openai/skills @ `49f948fa`](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431) | 44 | 31 | 14 | 5 | Both copies of the model guide still recommend retired models; the catalog itself is marked deprecated. | [OpenAI (skills, deprecated) page](vendors/openai-skills.md) · [proof](proof/openai__skills/) |
| Anthropic | [anthropics/skills @ `6e83444f`](https://github.com/anthropics/skills/tree/6e83444ffacecd38b93d1be8381967de84a427f6) | 20 | 11 | 3 | 1 | An evaluation helper defaults to a retired Claude model; a description is over the length limit. | [Anthropic page](vendors/anthropic.md) · [proof](proof/anthropics__skills/) |
| Cursor | [cursor/plugins @ `2d63484f`](https://github.com/cursor/plugins/tree/2d63484fd8cfee92618c79d2131d5e53822cb40f) | 175 | 9 | 16 | 2 | A marketplace skill cannot load because its description breaks YAML. | [Cursor page](vendors/cursor.md) · [proof](proof/cursor__plugins/) |
| Vercel | [vercel-labs/agent-skills @ `5a37a632`](https://github.com/vercel-labs/agent-skills/tree/5a37a6329fbad3666c3207392a6a7c0110e92efb) | 9 | 38 | 6 | 2 | Compiled guides contain 30 broken links; every intended file exists elsewhere in the skill. | [Vercel page](vendors/vercel.md) · [proof](proof/vercel-labs__agent-skills/) |
| Stripe | [stripe/ai @ `18b34650`](https://github.com/stripe/ai/tree/18b34650dd46dfe366d6c07e8f6eaad4f41ed8f8) | 77 | 28 | 8 | 0 | 4 install instructions, each repeated in all 7 packaged copies. | [Stripe page](vendors/stripe.md) · [proof](proof/stripe__ai/) |
| AMD | [amd/skills @ `755d85d0`](https://github.com/amd/skills/tree/755d85d0b78906fbf741f6a0c29fa2ae752517e5) | 29 | 11 | 29 | 2 | 3 evaluation helpers fail strict loading; Dokimi also wrongly suggested removing files AMD requires. | [AMD page](vendors/amd.md) · [proof](proof/amd__skills/) |
| Hugging Face | [huggingface/skills @ `b76dfd95`](https://github.com/huggingface/skills/tree/b76dfd959d2b2efdd4ccd385df702a962b659cf2) | 19 | 8 | 6 | 0 | 2 guides pipe a downloaded installer into a shell; a path example was misread as missing files. | [Hugging Face page](vendors/huggingface.md) · [proof](proof/huggingface__skills/) |
| Google Gemini | [google-gemini/gemini-skills @ `c4d0c62c`](https://github.com/google-gemini/gemini-skills/tree/c4d0c62c1240e08a90546186bf320600ab6a039a) | 4 | 4 | 0 | 0 | The CLI guide runs an installer from a changing branch; retired model names were correctly treated as migration notes. | [Google Gemini page](vendors/google-gemini.md) · [proof](proof/google-gemini__gemini-skills/) |
| Microsoft | [microsoft/typescript-skills @ `479d4dd7`](https://github.com/microsoft/typescript-skills/tree/479d4dd7022e9a3a1567591f71ad22f5b0f7fa80) | 6 | 4 | 3 | 0 | 4 guides fetch tools without fixed versions; a warning contradicted a guide that forbids the download. | [Microsoft page](vendors/microsoft.md) · [proof](proof/microsoft__typescript-skills/) |
| Cloudflare | [cloudflare/skills @ `2487fd59`](https://github.com/cloudflare/skills/tree/2487fd59c1c1dea517350e38d0a80ec13e03ee30) | 24 | 4 | 17 | 9 | 4 guides use floating install commands; a JSON reply piped into a fixed script was mistaken for downloaded code. | [Cloudflare page](vendors/cloudflare.md) · [proof](proof/cloudflare__skills/) |
| Supabase | [supabase/agent-skills @ `c9be0e93`](https://github.com/supabase/agent-skills/tree/c9be0e931b7930f7d02126d04774d904c381e7d7) | 2 | 1 | 0 | 0 | A published instruction links to a file on a contributor's own computer. | [Supabase page](vendors/supabase.md) · [proof](proof/supabase__agent-skills/) |
| GitHub (lever) | [github/lever @ `a0acf31d`](https://github.com/github/lever/tree/a0acf31d730d90248c30237225442bdd991f17b2) | 16 | 0 | 22 | 1 | No confirmed problems. Every flag was a false alarm or unclear. | [GitHub (lever) page](vendors/github-lever.md) · [proof](proof/github__lever/) |
| **Total** | 14 repositories | **1,623** | **976** | **943** | **107** | | |

## Flags before and after the Dokimi fix

A fix is in progress in Dokimi. The table shows the flags on the same vendor commits with and without it (see [false-alarms.md](false-alarms.md)). The counts below are all flags of the compared kinds, not only false alarms, so a drop is not the same as false alarms removed.

| Repository | Flags before | Flags after | Change |
|---|---:|---:|---:|
| [NVIDIA/skills](vendors/nvidia.md) | 2,671 | 2,224 | -447 |
| [openai/plugins](vendors/openai-plugins.md) | 1,383 | 1,345 | -38 |
| [openai/skills](vendors/openai-skills.md) | 92 | 91 | -1 |
| [anthropics/skills](vendors/anthropic.md) | 104 | 104 | 0 |
| [cursor/plugins](vendors/cursor.md) | 272 | 272 | 0 |
| [vercel-labs/agent-skills](vendors/vercel.md) | 84 | 83 | -1 |
| [stripe/ai](vendors/stripe.md) | 118 | 118 | 0 |
| [amd/skills](vendors/amd.md) | 64 | 41 | -23 |
| [huggingface/skills](vendors/huggingface.md) | 28 | 26 | -2 |
| [google-gemini/gemini-skills](vendors/google-gemini.md) | 18 | 18 | 0 |
| [microsoft/typescript-skills](vendors/microsoft.md) | 9 | 7 | -2 |
| [cloudflare/skills](vendors/cloudflare.md) | 44 | 42 | -2 |
| [supabase/agent-skills](vendors/supabase.md) | 11 | 11 | 0 |
| [github/lever](vendors/github-lever.md) | 138 | 120 | -18 |
| **Total** | **5,036** | **4,502** | **-534** |

Source: [proof/audit.json](proof/audit.json), [proof/pins.json](proof/pins.json), [proof/effects.json](proof/effects.json) and each repository's `verdicts.json`.
