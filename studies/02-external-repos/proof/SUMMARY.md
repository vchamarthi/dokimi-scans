# Dokimi lab: summary, 2 Dec 2026

All measurements with Dokimi (intel/dokimi main, pinned 1 Dec), Claude Code 2.1.333, Haiku and Sonnet. Codex not measured (G-002).

## Per repo
| Repo | What ran | Main result | PR draft |
|---|---|---|---|
| mkl-service, mkl_umath, mkl_fft, mkl_random, dpnp, scikit-learn-intelex, oneDAL | Guidance reach | Every guidance file reaches Claude Code where relevant | none needed |
| uxl-skills | Reach, routing, real loading, eval coverage | AGENTS.md never loads in Claude Code; skills load on their own 27% (Haiku) / 76% (Sonnet); build-debug overlaps library skills; evals never test triggering; 60% of skill requirements have a check. Container-slowdown boundary lifts description routing 87→93 of 99; real Claude Code (Sonnet) unchanged, 25 vs 24 of 33 | draft PRs on fork: [#1](https://github.com/vchamarthi/uxl-skills/pull/1), [#2](https://github.com/vchamarthi/uxl-skills/pull/2) |
| intel/skills | Routing, real loading, novelty (3 skills) | 70% load the right skill (Sonnet); ai-inference-deploy and the three dpnp skills blur; 23 of 35 skills have no evals. dpnp boundary sentences tried: no measurable gain (57→58 of 72), so no PR | none (branch kept) |
| optimization-zone | Real loading, novelty, docs as context | vLLM skill loads 4/4 but is listed as "skill" (folder name); docs pages add nothing to Haiku's answers on their own questions (77.8 vs 77.3) | draft PR on fork: [#2](https://github.com/vchamarthi/optimization-zone/pull/2) |
| oneDNN | Docs as context (10 pages, 10 q, 3 runs) | Pages do not help Haiku: 71.0 baseline vs 68.4 with docs; helped 3 / hurt 7 (p 0.34) | - |
| oneTBB | Docs as context (19 pages, 9 q, 3 runs) | Small, not significant gain: 74.1 vs 76.4; helped 6 / hurt 3 (p 0.51); clear gain only on hybrid-CPU core types | - |
| dpctl, oneDPL, xgboost | Free context only | No guidance files to measure | - |

## Dokimi
16 backlog items (`_dokimi-backlog/`). Draft PRs on the fork: [#95](https://github.com/vchamarthi/dokimi/pull/95) (four fixes: miscopied tokens, OAuth token in the claude-code profile, skills listed by folder name, turn limit) and [#96](https://github.com/vchamarthi/dokimi/pull/96) (Phase A: `actions/<name>` under `.github/` no longer fails; mkl-service scan fail 1 → 0). Also drafts [#97](https://github.com/vchamarthi/dokimi/pull/97)-[#101](https://github.com/vchamarthi/dokimi/pull/101): eval-naming lint and routing boundaries, reach `held` + `--reps`, `arms run --reps`, question label and leak/headroom, sign-in check and `--max-calls`. Dokimi PRs stay on the fork. Upstream PRs (2 Dec): [uxlfoundation/skills#25](https://github.com/uxlfoundation/skills/pull/25), [#26](https://github.com/uxlfoundation/skills/pull/26), [intel/optimization-zone#70](https://github.com/intel/optimization-zone/pull/70).

## Parked
Phase D (parked by the owner on 2 Dec; agents on real coding tasks): every target library is x86-only and the test machine's Linux VM is arm64 and no x86 machine was available. Also needs a Linux Claude Code binary download (owner's OK).
