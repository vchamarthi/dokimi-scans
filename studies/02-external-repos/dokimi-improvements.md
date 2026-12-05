# Dokimi limits this study found

Running [Dokimi](https://github.com/intel/dokimi) on 15 repositories it had never seen showed where Dokimi itself fell short. Each limit below has a fix in Dokimi, merged or submitted.

## Dokimi reported something false

| Problem | Why it matters to a Dokimi user | Status |
|---|---|---|
| With Claude Code signed in through an account instead of an API key, reach probes failed with "Not logged in". | Reach runs fail on every probe until the sign-in is passed through. | Fixed in Dokimi: [intel/dokimi#1563](https://github.com/intel/dokimi/pull/1563) |
| When the model miscopied one character of a hidden marker, Dokimi called the file "truncated". | Small files looked cut off when they had loaded fine. | Fixed in Dokimi: [intel/dokimi#1563](https://github.com/intel/dokimi/pull/1563) |
| A skill whose folder name differs from its declared name loaded correctly, but Dokimi marked the whole run invalid. | A working skill looked broken; the real issue (it is listed under the folder name) was hidden. | Fixed in Dokimi: [intel/dokimi#1563](https://github.com/intel/dokimi/pull/1563) |
| `repo scan` read a GitHub Action name such as `actions/cache` in a `.github/` file as a missing local folder. | A false failure in the free scan. | Fixed in Dokimi: [intel/dokimi#1564](https://github.com/intel/dokimi/pull/1564) |

## Dokimi could not measure something it should

| Problem | Why it matters to a Dokimi user | Status |
|---|---|---|
| Codex could not use a signed-in account inside Dokimi's isolated run. | Codex could not be measured. | Fix submitted to Dokimi: [intel/dokimi#1582](https://github.com/intel/dokimi/pull/1582) |
| Claude Code asks once before loading a file imported from outside the start folder; Dokimi's fresh test setup never answers, and reported "not loaded". | Reach could not tell "blocked until approved" from "never loads". | Fix submitted to Dokimi: [intel/dokimi#1559](https://github.com/intel/dokimi/pull/1559) |
| The default turn limit for real-loading runs ended most runs before a skill could load, and the run still said "ok". | Skills looked like they never load when the run was simply cut short. | Fixed in Dokimi: [intel/dokimi#1563](https://github.com/intel/dokimi/pull/1563) |
| When Claude Code reports no price for a model, the dollar cap either stopped after one call or did not apply. | No working spending limit on some commands. | Fixed in Dokimi: [intel/dokimi#1565](https://github.com/intel/dokimi/pull/1565) |
| Question generation treated a short product label as an installable package and asked about installing it. | Generated question sets could be about something that does not exist. | Fixed in Dokimi: [intel/dokimi#1561](https://github.com/intel/dokimi/pull/1561) |
| The leak check could not check generated questions, and the headroom check never flagged model-graded sets. | Neither check explained a "docs did not help" result. | Fixed in Dokimi: [intel/dokimi#1561](https://github.com/intel/dokimi/pull/1561) |

## What would have made the measurements cheaper or clearer

| Problem | Why it matters to a Dokimi user | Status |
|---|---|---|
| No sign-in check before a paid run. | A run without a working sign-in failed probe by probe instead of stopping at once. | Fixed in Dokimi: [intel/dokimi#1565](https://github.com/intel/dokimi/pull/1565) |
| Reach asked each question once. | One answer cannot tell a copy slip from real behaviour; repeats and a majority vote can. | Fix submitted to Dokimi: [intel/dokimi#1559](https://github.com/intel/dokimi/pull/1559) |
| Reach showed a grid of results without saying which ones were surprising. | The key uxl-skills finding needed manual reading; Dokimi now compares results with the assistant's documented loading rules and suggests a fix. | Fixed in Dokimi: [intel/dokimi#1580](https://github.com/intel/dokimi/pull/1580) |
| Nothing flagged eval sets whose prompts name their skill. | Such evals pass even when the skill never loads on its own. | Fix submitted to Dokimi: [intel/dokimi#1562](https://github.com/intel/dokimi/pull/1562) |
| Two overlapping skills showed up only as "wrong picks". | Many "wrong" picks are reasonable picks of a neighbouring skill; the real problem is an unclear boundary. | Fix submitted to Dokimi: [intel/dokimi#1562](https://github.com/intel/dokimi/pull/1562) |
| A valid novelty setup needed six model and provider options when only Claude Code's own models are available. | Easy to set up a run whose judge is not independent. | Fixed in Dokimi: [intel/dokimi#1578](https://github.com/intel/dokimi/pull/1578) |
| Docs-as-context runs could not be repeated inside one command. | Single runs looked significant and were not; repeats had to be pooled by hand. | Fix submitted to Dokimi: [intel/dokimi#1560](https://github.com/intel/dokimi/pull/1560) |

Where each limit showed up is described on the repo pages: [mkl-service](repos/mkl-service.md), [uxl-skills](repos/uxl-skills.md), [optimization-zone](repos/optimization-zone.md), [oneDNN](repos/oneDNN.md), [oneTBB](repos/oneTBB.md).
