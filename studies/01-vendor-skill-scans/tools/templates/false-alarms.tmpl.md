# Where Dokimi was wrong

**Dokimi raised {g:false} false alarms in this study, against {g:real} confirmed finding occurrences. Two rules caused {fact:top2_sum} of them.**

A **false alarm** is a flag that a person checked against the source and found to be wrong. Of the {g:judged} flags that were judged real, false or unclear, {fact:false_share} were false alarms.

False alarms are not free. Each one costs a reviewer time. Some are worse than noise: the most common one advised deleting files that vendors need.

[Study README](README.md) · [Results](results.md) · [Raw backlog notes](proof/backlog.md)

## The two big causes

- **"Unused file" ({fact:top1} false alarms).** Dokimi flags a file in a skill folder when no skill text names it, and suggests removing it. But many of those files are meant for people or for a release process, not for the assistant: skill cards, license notices, benchmark reports. NVIDIA and AMD both require such files ([NVIDIA](vendors/nvidia.md), [AMD](vendors/amd.md)). Other files are reached through a script import or a wildcard.
- **"No 'when' in the description" ({fact:top2} false alarms).** Dokimi checks that a skill's description says when to use it, by looking for phrases such as "use when". Many descriptions make that clear in other ways: a direct task ("Build, debug, or review …"), a slash command, or example requests. A phrase list cannot see that.

## By rule

"Flags changed by the fixes" is the change in all flags from that rule when the same files were scanned again with the fixed Dokimi. It covers every repository and includes flags that were real, so it is not a count of false alarms removed.

{{FALSE_TABLE}}

## By repository

{{FALSE_BY_VENDOR}}

## What was changed

The fixes are in a [draft pull request on a public fork]({fact:fix_pr}). They are **not yet in a Dokimi release**. The replay used fork commit `{fact:replay_sha7}`.

- **Unused files:** the scanner now recognizes skill cards and benchmark reports at the skill root, and keeps its checks on files the assistant is meant to read.
- **Missing files and links:** the scanner now reads Markdown code blocks correctly, ignores files the text says to create or says are absent, checks the real target of a link rather than its label, and ignores plain `../` notation.
- **Install commands:** the parser now reads command arguments properly, so flags and quoted examples are no longer counted as packages, and commands the text forbids are no longer flagged. A fixed script that only reads downloaded data is no longer treated as running downloaded code.
- **Emoji and model names:** normal emoji display markers no longer count as hidden characters, and model-like words inside program code no longer count as model choices.
- **Descriptions and tooling:** more clear activation cues are accepted. Test runners named in a CI step or imported by test files are now found, and so are TypeScript configurations. A reference to a file in a named sibling skill is now looked up in that skill.

On the same vendor commits, total flags fell from {fact:replay_before} to {fact:replay_after} ({fact:replay_drop} fewer). The "unused file" rule alone fell by {fact:unused_drop}. Finding the missing test runners also exposed an existing "no type check found" note in {fact:typecheck_new} repositories. Those notes are information, not new vendor defects. The full replay is in [proof/effects.md](proof/effects.md).

## What still needs a person

- **Descriptions.** The trigger-wording rule barely changed. Whether a description helps an assistant choose the right skill can only be settled by testing with a real assistant.
- **Install layout.** Many links work when a whole plugin is installed and break when one skill folder is copied alone. Which layout matters depends on how users install it.
- **Policy choices.** Some vendors deliberately install the latest version. A scanner can show the trade-off but cannot decide it.
- **Intent of a file.** Whether a file is for the assistant, for people, or for a release script still needs someone who knows the project.

## Proof

- [proof/backlog.md](proof/backlog.md): each false-alarm rule with an example and a link to the reviewer's note.
- [proof/effects.md](proof/effects.md) and [proof/effects.json](proof/effects.json): the replay, before and after, by repository and rule.
- Each repository's `verdicts.json` in [proof/](proof/): every false alarm with its reason.
