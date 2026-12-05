# What this study found wrong in Dokimi

Running Dokimi on repositories it had never seen exposed problems in Dokimi itself. Each one is written up in [proof/_dokimi-backlog/](proof/_dokimi-backlog/) with what was seen, the run that shows it, the proposed fix, and how to test it.

Fixes live in two places. Small fixes were drafted as pull requests on a fork of Dokimi, [vchamarthi/dokimi](https://github.com/vchamarthi/dokimi). Three items were fixed in Dokimi itself, [intel/dokimi](https://github.com/intel/dokimi). States were checked on 5 Dec 2026.

## Bugs: Dokimi reported something false

| ID | What went wrong | Effect on results | Fix |
|---|---|---|---|
| [B-001](proof/_dokimi-backlog/B-001-oauth-token-dropped.md) | When Claude Code was signed in with an account rather than an API key, Dokimi's Claude Code profile did not pass the sign-in through to its isolated test run. Every probe failed with "Not logged in". | Reach runs failed until a corrected profile was used. See the failed and passing [mkl-service smoke runs](repos/mkl-service.md#every-run). | [vchamarthi/dokimi#95](https://github.com/vchamarthi/dokimi/pull/95), open, draft |
| [B-004](proof/_dokimi-backlog/B-004-misread-token-counted-as-truncated.md) | When the model miscopied one character of a hidden marker, Dokimi reported the file as "truncated". The files were far too small to be cut off. | Scattered false "truncated" cells in six reach runs. This study counts them as loaded. | [vchamarthi/dokimi#95](https://github.com/vchamarthi/dokimi/pull/95), open, draft |
| [B-012](proof/_dokimi-backlog/B-012-listing-by-folder-name.md) | A skill whose folder name differs from its declared name loaded correctly, but Dokimi called the whole run invalid ("skill not listed"). | The first optimization-zone real-loading run was marked invalid. Renaming the folder showed the skill worked all along. See [optimization-zone](repos/optimization-zone.md). | [vchamarthi/dokimi#95](https://github.com/vchamarthi/dokimi/pull/95), open, draft |
| A-001 | `repo scan` read `actions/cache` in a `.github/` instruction file as a missing local folder. It is a GitHub Action. | One false failed claim in the free scan of mkl-service. See [mkl-service](repos/mkl-service.md#free-checks). | [vchamarthi/dokimi#96](https://github.com/vchamarthi/dokimi/pull/96), open, draft |

## Gaps: Dokimi could not measure something it should

| ID | What went wrong | Effect on results | Fix |
|---|---|---|---|
| [G-002](proof/_dokimi-backlog/G-002-codex-subscription-login.md) | Codex could not use an account sign-in inside Dokimi's isolated run. | Codex was not measured in this study. | intel/dokimi#1582, open (upstream Dokimi) |
| [G-007](proof/_dokimi-backlog/G-007-import-from-ancestor-claude-md.md) | Claude Code asks once before loading a file imported from outside the start folder. Dokimi's fresh test setup never gives that approval and reported "not loaded" where a real user would see a prompt. | Two uxl-skills cells could not be measured. See [uxl-skills](repos/uxl-skills.md). | [vchamarthi/dokimi#98](https://github.com/vchamarthi/dokimi/pull/98) (new "held" result), open, draft |
| [G-008](proof/_dokimi-backlog/G-008-trigger-probe-turn-limit.md) | The default turn limit for real-loading runs is so low that most runs ended before the assistant could load a skill, and the run still reported "ok". | The first uxl-skills Haiku run is invalid; it was redone with a higher limit. | [vchamarthi/dokimi#95](https://github.com/vchamarthi/dokimi/pull/95), open, draft |
| [G-009](proof/_dokimi-backlog/G-009-cost-caps-on-subscription.md) | When Claude Code reports no price for a model, Dokimi's dollar cap either stops after one call or does not apply at all. Some commands record a price and others do not. | No single total cost for this study; one coverage smoke run stopped after one call. | [vchamarthi/dokimi#101](https://github.com/vchamarthi/dokimi/pull/101) (`--max-calls`), open, draft |
| [G-014](proof/_dokimi-backlog/G-014-product-name-in-questions.md) | Question generation treated a short product label as a real installable package and asked about installing it. | The first optimization-zone question set was discarded and regenerated with a descriptive name. | [vchamarthi/dokimi#100](https://github.com/vchamarthi/dokimi/pull/100), open, draft |
| [G-016](proof/_dokimi-backlog/G-016-leak-headroom-silent-on-generated-questions.md) | The leak check cannot check generated questions (they carry no grading key), and the headroom check never flags judge-graded sets. Both say nothing useful about why docs did not help. | Leak checks on all three doc sets were inconclusive. | [vchamarthi/dokimi#100](https://github.com/vchamarthi/dokimi/pull/100), open, draft |

## Features: things that would have made the study cheaper or clearer

| ID | Idea | Why | Fix |
|---|---|---|---|
| [F-003](proof/_dokimi-backlog/F-003-auth-preflight.md) | Check the sign-in with one call before a paid run starts. | An unsigned harness otherwise fails every probe one by one; the Codex attempt took minutes to fail. | [vchamarthi/dokimi#101](https://github.com/vchamarthi/dokimi/pull/101), open, draft |
| [F-005](proof/_dokimi-backlog/F-005-repeat-and-vote.md) | Repeat reach probes and take the majority; re-check only surprising cells. | One answer per cell cannot tell a copy slip from real behaviour (see B-004). | [vchamarthi/dokimi#98](https://github.com/vchamarthi/dokimi/pull/98), open, draft |
| [F-006](proof/_dokimi-backlog/F-006-explain-against-profile.md) | Compare each reach result with the assistant's documented loading rules and print a plain finding with a fix hint. | The uxl-skills AGENTS.md finding needed manual reading of the matrix. | intel/dokimi#1580, merged (upstream Dokimi) |
| [F-010](proof/_dokimi-backlog/F-010-explicit-invocation-evals.md) | Flag eval sets whose prompts name their skill, and derive prompts that do not. | Such evals can never catch a skill that fails to load. See [uxl-skills](repos/uxl-skills.md). | [vchamarthi/dokimi#97](https://github.com/vchamarthi/dokimi/pull/97), open, draft |
| [F-011](proof/_dokimi-backlog/F-011-overlap-aware-routing.md) | Report two overlapping skills as a boundary problem, with the words they share. | A "wrong" pick is often a defensible pick of a neighbouring skill. | [vchamarthi/dokimi#97](https://github.com/vchamarthi/dokimi/pull/97), open, draft |
| [F-013](proof/_dokimi-backlog/F-013-novelty-sensible-defaults-on-subscription.md) | One option for a valid novelty setup when only Claude Code's own models are available. | Without it, six model and provider options were needed. | intel/dokimi#1578, merged (upstream Dokimi) |
| [F-015](proof/_dokimi-backlog/F-015-arms-reps.md) | Repeat a docs-as-context run inside one command, with paired per-question differences and a noise floor. | Repeats had to be run separately and pooled by hand; single runs looked significant and were not. | [vchamarthi/dokimi#99](https://github.com/vchamarthi/dokimi/pull/99), open, draft |

## Not traced to a run here

- A-001 has no file of its own in `proof/_dokimi-backlog/`; it appears only in that folder's [README](proof/_dokimi-backlog/README.md). The rerun showing the false fail gone after the fix is not among the saved runs.
