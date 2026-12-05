# Study 1: What do free checks find in vendor skill catalogs?

**Short answer: real, fixable problems in most catalogs, and almost as many false alarms. A person still has to judge each flag.**

| {g:real} | {g:false} | {fact:repos} | {fact:spend} |
|:---:|:---:|:---:|:---:|
| confirmed finding occurrences* | false alarms | vendor repositories ({fact:skill_files} skill files) | model spend |

\* Occurrences, not distinct problems. A problem copied into several packages counts once per copy, so big catalogs with many copies get big numbers. See [Limits](#limits).

[Results table](results.md) · [Vendor pages](#vendor-pages) · [Where Dokimi was wrong](false-alarms.md) · [Raw proof](proof/)

## The question

AI coding assistants read instruction files before they work. The main kind is a **skill**: a folder with a `SKILL.md` file that teaches the assistant one task. Large companies now publish catalogs of hundreds of skills.

Those files can go wrong in quiet ways. A link points to a file that is not there. An install step pulls whatever version is newest. An example names an AI model that has been retired.

[Dokimi](https://github.com/intel/dokimi) is an open-source command-line tool that checks these instruction files. We asked: if you run only its free checks, with no AI model at all, on real vendor catalogs, what does it find? And how often is it right?

### Terms used

- **Skill**: a folder with a `SKILL.md` file. The file tells an AI coding assistant how to do one task. It may come with scripts and reference documents.
- **Frontmatter**: the short settings block at the top of `SKILL.md`, written in YAML. It holds the skill's `name` and `description`. Assistants use the description to decide when to load the skill.
- **AGENTS.md and rules**: instruction files that apply to a whole repository rather than one task.
- **Pinned commit**: the exact snapshot of a repository that was scanned, named by its Git commit ID. Every link in this study points to that snapshot, so you see what Dokimi saw, even if the vendor has changed the file since.
- **Finding occurrence**: one flag at one place. One mistake copied into five packages is five occurrences.
- **Real**: a person checked the source and confirmed the problem.
- **False alarm**: a person checked the source and found Dokimi was wrong.
- **Unclear**: the source alone could not settle it. Often the answer depends on how the skill is installed.
- **Information**: accurate observations that are not defects, such as size notes, duplicate copies, or retired model names in a migration guide.
- **Floating install**: an install command with no fixed version, such as `pip install foo`. People who run it on different days can get different software.
- **Piping a download into a shell**: a command like `curl … | sh`, which runs downloaded code before anyone can read it.

## What ran

- **{fact:command_kinds} free Dokimi commands** on each repository: `repo scan`, `repo inspect`, `repo budget`, `catalog formats`, `catalog check --kind skills --strict` and `catalog eval --tier static`. That is {fact:commands} command runs in all, about {fact:command_minutes} minutes of compute. The [method](proof/method.md) says what each one checks, and [cli-help.txt](proof/cli-help.txt) lists the tool's commands.
- **Offline.** The scans ran with no network access and no model credentials. **No AI model was called** ({fact:model_calls} model calls). No vendor script or installer was run.
- **Pinned commits.** Each repository was cloned at its default branch, and the commit ID was recorded in [pins.json](proof/pins.json). The checkout was confirmed clean before each scan.
- **One Dokimi version.** All scans used Dokimi at commit [`{fact:dokimi_sha7}`](https://github.com/intel/dokimi/commit/{fact:dokimi_sha}) from the public `intel/dokimi` main branch.
- **Scan date:** {fact:scan_date}.
- **A person judged every flag.** Each flag was checked against the source and marked real, false, unclear or information, with a written reason. These judgments are in each repository's `verdicts.json` ledger.

## What we found

- **Links and files that are not there**, in {fact:vendors_links} of {fact:repos} repositories. NVIDIA's catalog has {v:nvidia:real:link-escapes-skill} links to files that do not exist ([NVIDIA](vendors/nvidia.md)). Vercel's compiled guides have {v:vercel:real:link} broken links, all to files that do exist one folder away ([Vercel](vendors/vercel.md)). Supabase links to a file on a contributor's own computer ([Supabase](vendors/supabase.md)).
- **Install steps that can change under you**, in {fact:vendors_installs} repositories: {g:real:install-unpinned} floating installs and {g:real:pipe-to-shell} downloads piped straight into a shell. Stripe's {v:stripe:real} findings all come from a handful of such instructions, repeated in every packaged copy ([Stripe](vendors/stripe.md)).
- **Retired AI models used as live examples or defaults**, in {fact:vendors_models} repositories ({g:real:legacy-model-id} occurrences). Anthropic's MCP evaluation helper defaults to a retired model ([Anthropic](vendors/anthropic.md)). OpenAI's older model guide still recommends retired models ([OpenAI skills](vendors/openai-skills.md)).
- **Packaging that breaks the skill format**, in {fact:vendors_format} repositories. One Cursor skill cannot be read because of a YAML mistake ([Cursor](vendors/cursor.md)). Declared skill names that differ from the folder name, which the open format does not allow, were confirmed {g:real:name-mismatch} times.
- **Dokimi was wrong {g:false} times.** The two noisiest rules caused {fact:top2_sum} of those. Fixes to Dokimi cut the flags on the same files from {fact:replay_before} to {fact:replay_after} ([Where Dokimi was wrong](false-alarms.md)). GitHub's lever catalog had no confirmed problem at all ([GitHub lever](vendors/github-lever.md)).

## What it means

- **Cheap checks find real defects.** Broken links, floating installs and retired models are easy to fix once found, and easy to miss by eye in a catalog of hundreds of files. These checks need no model and no network.
- **A flag is a lead, not a verdict.** {fact:false_share} of the judged flags were false alarms. Acting on them blindly would cause harm: the most common false alarm advised deleting files that vendors require.
- **Do not rank vendors by these numbers.** Counts grow with catalog size and with the number of packaged copies. The repositories differ in purpose, size and packaging.
- **Effect on assistants was not measured.** No model ran. A broken link or a retired model is a defect in the file. This study does not show how often it changes what an assistant does.

## Limits

- **Counts are occurrences, not prevalence.** They count flags in these {fact:repos} snapshots. They do not estimate how common problems are across all skills.
- **Copies repeat findings.** Several vendors publish the same skill in more than one package, and each copy is counted. NVIDIA's numbers are large partly for this reason: some of its skills ship both as a single folder and in a plugin bundle, and {fact:nvidia_plugin_real} of its confirmed occurrences are in plugin-bundle copies. The rest comes from size: it is the largest catalog here and holds {fact:nvidia_share_real} of all confirmed occurrences.
- **A snapshot at the pinned commit.** Vendors may have fixed some problems since. NVIDIA's main branch had already moved on when the pin was re-checked.
- **A person judged every flag.** Judgments were made from the source alone, with a written reason for each. Another reviewer could judge some differently, especially the unclear ones. Every judgment is in the ledgers so you can check it.
- **False alarms are a real cost.** {g:false} false alarms against {g:real} confirmed occurrences means a reviewer spends real time sorting flags.
- **No vendor was contacted.** These are outside observations of public repositories. Nothing here has been confirmed by the vendors.
- **The fixes are not released yet.** The improved scanner is in a [draft pull request]({fact:fix_pr}) on a public fork. Released Dokimi still gives the baseline results.

## Vendor pages

| Vendor | Real | False | Unclear |
|---|---:|---:|---:|
| [NVIDIA](vendors/nvidia.md) | {v:nvidia:real} | {v:nvidia:false} | {v:nvidia:unclear} |
| [OpenAI (plugins)](vendors/openai-plugins.md) | {v:openai-plugins:real} | {v:openai-plugins:false} | {v:openai-plugins:unclear} |
| [OpenAI (skills, deprecated)](vendors/openai-skills.md) | {v:openai-skills:real} | {v:openai-skills:false} | {v:openai-skills:unclear} |
| [Anthropic](vendors/anthropic.md) | {v:anthropic:real} | {v:anthropic:false} | {v:anthropic:unclear} |
| [Cursor](vendors/cursor.md) | {v:cursor:real} | {v:cursor:false} | {v:cursor:unclear} |
| [Vercel](vendors/vercel.md) | {v:vercel:real} | {v:vercel:false} | {v:vercel:unclear} |
| [Stripe](vendors/stripe.md) | {v:stripe:real} | {v:stripe:false} | {v:stripe:unclear} |
| [AMD](vendors/amd.md) | {v:amd:real} | {v:amd:false} | {v:amd:unclear} |
| [Hugging Face](vendors/huggingface.md) | {v:huggingface:real} | {v:huggingface:false} | {v:huggingface:unclear} |
| [Google Gemini](vendors/google-gemini.md) | {v:google-gemini:real} | {v:google-gemini:false} | {v:google-gemini:unclear} |
| [Microsoft](vendors/microsoft.md) | {v:microsoft:real} | {v:microsoft:false} | {v:microsoft:unclear} |
| [Cloudflare](vendors/cloudflare.md) | {v:cloudflare:real} | {v:cloudflare:false} | {v:cloudflare:unclear} |
| [Supabase](vendors/supabase.md) | {v:supabase:real} | {v:supabase:false} | {v:supabase:unclear} |
| [GitHub (lever)](vendors/github-lever.md) | {v:github-lever:real} | {v:github-lever:false} | {v:github-lever:unclear} |

## Files in this study

- [results.md](results.md): one row per repository, with links to the pinned commit.
- [vendors/](vendors/): one page per repository, with the main findings and false alarms.
- [false-alarms.md](false-alarms.md): where Dokimi was wrong and what was changed.
- [proof/](proof/): command receipts, raw output, reviewer notes and the verdict ledgers.
- [tools/build.py](tools/build.py): builds every page here from the proof files. Every count comes from the ledgers, and every GitHub link is pinned to the scanned commit by the script. The wording, the file paths and line numbers that the links point to, and the scan date are written in [tools/content.py](tools/content.py) and the templates; the script stops if a highlighted ledger row cannot be found. Run `python3 tools/build.py --check` to confirm the pages match the proof.
