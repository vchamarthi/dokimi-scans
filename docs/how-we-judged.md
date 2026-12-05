# How we judged each finding

A tool that flags problems is only useful if its flags are right. So **a person read the source behind every flag** in the vendor scan and gave it one of four verdicts.

| Verdict | Meaning |
|---|---|
| **Real** | The problem is there in the source. Example: a link points to a file that doesn't exist at that commit. |
| **False alarm** | The source contradicts the flag. Example: a file flagged as "unused" is kept on purpose for human reviewers. |
| **Unclear** | The source alone doesn't settle it. Example: a sibling file exists when a whole plugin is installed, but is missing when one skill folder is copied by itself. |
| **Info** | Accurate but not a defect: an inventory note, a repeat of another flag, or a suggestion with no evidence of harm. |

## Rules we followed

- **Pinned commits.** Every repository was checked at one exact commit, recorded in [pins.json](../reproduce/pins.json). Vendors may have fixed things since.
- **Offline and read-only.** The scans ran without network access and without model credentials. No vendor code, installer or script was run.
- **Occurrences, not unique bugs.** A catalog that publishes the same skill in several places repeats the same problem, and each copy counts. This is why large catalogs such as NVIDIA's show big numbers. The totals don't measure how buggy a vendor is.
- **Not a ranking.** The repositories were chosen to cover different vendors and install styles, not to compare quality.
- **False alarms are reported too.** A tool's noise costs people time. Every false-alarm cause is listed in [false alarms](../studies/01-vendor-skill-scans/false-alarms.md).
- **No vendor was contacted.** This repository reports what the files showed. It has not been reviewed by the vendors.

The measurement study judges results differently. It repeats each AI run and compares against a baseline with no guidance, because AI answers vary from run to run. Where a difference is too small to trust, the study says so. See [external repos](../studies/02-external-repos/).
