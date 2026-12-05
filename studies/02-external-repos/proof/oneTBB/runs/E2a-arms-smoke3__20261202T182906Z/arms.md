# Treatment-arm comparison — oneTBB C++ threading library

- Model: `claude-cli/haiku`
- Harness: `arms-runner`
- Plugin set: `none` (`sha256:e3b0c44298fc1c149afbf4c8996fb924`)
- Arms: `baseline`, `docs`
- Baseline arm: `baseline`
- Questions: 3

## Summary (avg aggregate score, 0–100)

| Arm | Avg | Δ vs baseline | n | Errors |
| --- | ---: | ---: | ---: | ---: |
| `baseline` | 79.1 | (baseline) | 3 | 0 |
| `docs` | 81.1 | +2.1 | 3 | 0 |

## Paired significance vs baseline

_Each arm is paired per question against `baseline`. p-values are Holm-Bonferroni-adjusted across the 1 treatment arm(s); **Sig.** uses the adjusted value. The 95% CI is not adjusted._

| Arm | Δ (paired) | 95% CI | Cohen's d_z | Effect | p | p (adj) | Sig. | n |
| --- | ---: | :---: | ---: | --- | ---: | ---: | :---: | ---: |
| `docs` | +2.1 | [-inf, +inf] | +1.28 | large | 0.2500 | — | — | 3 |

## Cost & latency

| Arm | Cost (USD) | Prompt tok | Completion tok | Mean latency (s) | Mean TTFT (s) | Cache hit | n |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `baseline` | — | 2142 | 10268 | 16.429 | — | 0.0% | 3 |
| `docs` | — | 15878 | 8060 | 13.503 | — | 0.0% | 3 |

## Per-question scores

| Question | `baseline` | `docs` |
| --- | ---: | ---: |
| When nesting an inner tbb::parallel_for inside an outer tbb:… | 84 | 84 |
| What is the difference between cancelling work via task_grou… | 69 | 72 |
| What does tbb::task_arena::constraints::max_threads_per_core… | 85 | 88 |
