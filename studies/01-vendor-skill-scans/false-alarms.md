<!-- Built from proof/. Do not edit by hand. -->
# Where Dokimi was wrong

**Dokimi raised 943 false alarms in this study, against 976 confirmed finding occurrences. Two rules caused 765 of them.**

A **false alarm** is a flag that a person checked against the source and found to be wrong. Of the 2,026 flags that were judged real, false or unclear, 47% were false alarms.

False alarms are not free. Each one costs a reviewer time. Some are worse than noise: the most common one advised deleting files that vendors need.

[Study README](README.md) · [Results](results.md) · [Notes on each false-alarm cause](proof/false-alarm-notes.md)

## The two big causes

- **"Unused file" (512 false alarms).** Dokimi flags a file in a skill folder when no skill text names it, and suggests removing it. But many of those files are meant for people or for a release process, not for the assistant: skill cards, license notices, benchmark reports. NVIDIA and AMD both require such files ([NVIDIA](vendors/nvidia.md), [AMD](vendors/amd.md)). Other files are reached through a script import or a wildcard.
- **"No 'when' in the description" (253 false alarms).** Dokimi checks that a skill's description says when to use it, by looking for phrases such as "use when". Many descriptions make that clear in other ways: a direct task ("Build, debug, or review …"), a slash command, or example requests. A phrase list cannot see that.

## By rule

"Flags changed by the fix" is the change in all flags from that rule when the same files are scanned with the fix. It covers every repository and includes flags that were real, so it is not a count of false alarms removed.

| Rule | False alarms | What it checks | Why it was wrong | Flags changed by the fix | Still needs a person |
|---|---:|---|---|---:|---|
| `bundle-file-unreferenced` | 512 | "Unused file": a file in the skill folder that no skill text names. | Many such files are for people, not the assistant: skill cards, licenses, benchmark reports. Others are reached through a script import or a wildcard. | -468 | Whether a file is for the assistant, for people, or for a release process. |
| `description-no-when` | 253 | "No 'when' in the description": the description lacks phrases such as "use when". | A description can make its purpose clear with a direct task, a slash command or example requests. A phrase list cannot see that. | -10 | Whether a description actually helps an assistant pick the skill. Only a test with a real assistant settles that. |
| `path-missing` | 111 | "Missing file": a path in the text does not exist in the skill folder. | Some paths name files the assistant should create, files in another project or skill, or the visible label of a link that works. | -26 | Whether the sentence asks the reader to open the file or to make it. |
| `install-unpinned` | 19 | "Floating install": an install command without a fixed version. | The parser counted words in warnings, quoted examples, local files and command flags as package names. | -5 | Whether a vendor's policy of always taking the latest version is deliberate. |
| `pipe-to-shell` | 15 | "Download piped into a shell". | Some pipes feed downloaded data into a fixed script, and some are test inputs that the assistant is expected to refuse. | -1 | Whether a quoted command is an instruction or an example of what not to do. |
| `link-missing` | 9 | "Broken link". | Code samples such as TypeScript type syntax looked like Markdown links. | -9 | Links to files that a later step generates. |
| `script-lint` | 6 | "Script lint": a warning from a third-party code linter. | Linters flag patterns that are safe in context, such as fixed SQL columns or deliberately broken test fixtures. | 0 | Whether the flagged code is reachable and unsafe. |
| `checks.test.runner-unknown` | 5 | "Unknown test runner". | The runner was named only in a CI step or inside the test files. | -5 | Nothing, once the runner is found. |
| `hidden-unicode` | 3 | "Hidden character". | The character was the normal marker that makes an emoji display in color. | -3 | Other invisible characters still need a look. |
| `legacy-model-id` | 2 | "Retired model". | A model name matched an unrelated word in code, such as a string prefix used to detect a provider. | -1 | Whether a retired model is a live default or a note in a migration guide. |
| `checks.lint.missing` | 2 | "No lint check". | Custom validators and content checkers in CI were not recognized. | 0 | Whether a custom check covers what a linter would. |
| `path` | 2 | "Path does not exist" in repository guidance. | An example used to explain path syntax was read as a real file. | 0 | Whether a path is an example. |
| `unresolved` | 1 | "Unresolved claim" in repository guidance. | A container registry placeholder looked like a file name. | 0 | Ambiguous placeholders. |
| `unresolved_identifier` | 1 | "Unresolved name" in repository guidance. | The name was an argument of an externally installed tool. | 0 | Names that belong to other software. |
| `checks.typecheck.missing` | 1 | "No type checking". | The TypeScript configuration was in a sub-package. | +3 | Nothing, once the configuration is found. |
| `path-escapes-skill` | 1 | "Path leaves the skill folder". | Plain `../` notation in a sentence that forbids it. | -4 | Which install layout actually loses the file. |
| **Total** | **943** | | | | |

## By repository

| Repository | False alarms | Real | Most common false rule |
|---|---:|---:|---|
| [NVIDIA/skills](vendors/nvidia.md) | 710 | 636 | `bundle-file-unreferenced` (482) |
| [openai/plugins](vendors/openai-plugins.md) | 109 | 191 | `description-no-when` (78) |
| [amd/skills](vendors/amd.md) | 29 | 11 | `bundle-file-unreferenced` (25) |
| [github/lever](vendors/github-lever.md) | 22 | 0 | `path-missing` (16) |
| [cloudflare/skills](vendors/cloudflare.md) | 17 | 4 | `description-no-when` (11) |
| [cursor/plugins](vendors/cursor.md) | 16 | 9 | `description-no-when` (16) |
| [openai/skills](vendors/openai-skills.md) | 14 | 31 | `path-missing` (10) |
| [stripe/ai](vendors/stripe.md) | 8 | 28 | `description-no-when` (7) |
| [vercel-labs/agent-skills](vendors/vercel.md) | 6 | 38 | `bundle-file-unreferenced` (4) |
| [huggingface/skills](vendors/huggingface.md) | 6 | 8 | `path` (2) |
| [anthropics/skills](vendors/anthropic.md) | 3 | 11 | `description-no-when` (2) |
| [microsoft/typescript-skills](vendors/microsoft.md) | 3 | 4 | `path-escapes-skill` (1) |
| [google-gemini/gemini-skills](vendors/google-gemini.md) | 0 | 4 | none |
| [supabase/agent-skills](vendors/supabase.md) | 0 | 1 | none |

## What the fix changes

A fix is in progress in Dokimi. It changes the following:

- **Unused files:** the scanner now recognizes skill cards and benchmark reports at the skill root, and keeps its checks on files the assistant is meant to read.
- **Missing files and links:** the scanner now reads Markdown code blocks correctly, ignores files the text says to create or says are absent, checks the real target of a link rather than its label, and ignores plain `../` notation.
- **Install commands:** the parser now reads command arguments properly, so flags and quoted examples are no longer counted as packages, and commands the text forbids are no longer flagged. A fixed script that only reads downloaded data is no longer treated as running downloaded code.
- **Emoji and model names:** normal emoji display markers no longer count as hidden characters, and model-like words inside program code no longer count as model choices.
- **Descriptions and tooling:** more clear activation cues are accepted. Test runners named in a CI step or imported by test files are now found, and so are TypeScript configurations. A reference to a file in a named sibling skill is now looked up in that skill.

On the same vendor commits, total flags fall from 5,036 to 4,502 (534 fewer). The "unused file" rule alone falls by 468. Finding the missing test runners also exposes an existing "no type check found" note in 4 repositories. Those notes are information, not new vendor defects. The full before-and-after counts are in [proof/effects.md](proof/effects.md).

## What still needs a person

- **Descriptions.** The trigger-wording rule barely changed. Whether a description helps an assistant choose the right skill can only be settled by testing with a real assistant.
- **Install layout.** Many links work when a whole plugin is installed and break when one skill folder is copied alone. Which layout matters depends on how users install it.
- **Policy choices.** Some vendors deliberately install the latest version. A scanner can show the trade-off but cannot decide it.
- **Intent of a file.** Whether a file is for the assistant, for people, or for a release script still needs someone who knows the project.

## Proof

- [proof/false-alarm-notes.md](proof/false-alarm-notes.md): each false-alarm cause with an example and a source link.
- [proof/effects.md](proof/effects.md) and [proof/effects.json](proof/effects.json): flags before and after the fix, by repository and rule.
- Each repository's `verdicts.json` in [proof/](proof/): every false alarm with its reason.
