# Run report: {repo} / {step}

## 1. Identity (filled automatically)
| Field | Value |
|---|---|
| Repo commit | `{sha}` |
| Started (UTC) | {start} |
| Duration | {duration} s |
| Exit code | {exit} |
| Stopped on a usage/rate limit | {limit} |
| Dokimi / Claude Code / Codex | {dokimi} / {claude} / {codex} |
| Model calls expected | {expected} |
| Files captured | {nfiles} (see files.json) |
| Note | {note} |

Command:
```
{command}
```

## 2. Question this run answers
<!-- one sentence; copied from the plan step -->

## 3. Setup
- Harness, model, judge, reps, turns, budget flags:
- Arms / scenarios / tasks / query set (with file hashes):
- Isolation: workspace, HOME/config dir, settings sources, network:
- Deviations from the plan, and why:

## 4. Raw results
<!-- tables straight from the tool output; link the files -->

## 5. Validity checks
- [ ] Smoke cell passed before the batch
- [ ] Every scenario/cell answered (no silent errors, timeouts or limits)
- [ ] Results match the run's own summary file
- [ ] Repo commit unchanged during the run
- [ ] Spend/calls within the estimate (actual vs expected)

## 6. Findings
| # | Finding | Evidence (file:line or table row) | Confidence | Feeds PR? |
|---|---|---|---|---|

## 7. Surprises, failures, and Dokimi bugs seen

## 8. Decision
<!-- continue / rerun with change / stop; what the next step is -->
