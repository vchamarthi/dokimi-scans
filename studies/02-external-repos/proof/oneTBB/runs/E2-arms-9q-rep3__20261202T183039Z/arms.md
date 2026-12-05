# Treatment-arm comparison — oneTBB C++ threading library

- Model: `claude-cli/haiku`
- Harness: `arms-runner`
- Plugin set: `none` (`sha256:e3b0c44298fc1c149afbf4c8996fb924`)
- Arms: `baseline`, `docs`
- Baseline arm: `baseline`
- Questions: 9

## Summary (avg aggregate score, 0–100)

| Arm | Avg | Δ vs baseline | n | Errors |
| --- | ---: | ---: | ---: | ---: |
| `baseline` | 76.0 | (baseline) | 9 | 0 |
| `docs` | 74.3 | -1.6 | 9 | 0 |

## Paired significance vs baseline

_Each arm is paired per question against `baseline`. p-values are Holm-Bonferroni-adjusted across the 1 treatment arm(s); **Sig.** uses the adjusted value. The 95% CI is not adjusted._

| Arm | Δ (paired) | 95% CI | Cohen's d_z | Effect | p | p (adj) | Sig. | n |
| --- | ---: | :---: | ---: | --- | ---: | ---: | :---: | ---: |
| `docs` | -1.6 | [-6.3, +2.1] | -0.29 | small | 0.5000 | 0.5000 | no | 9 |

## Cost & latency

| Arm | Cost (USD) | Prompt tok | Completion tok | Mean latency (s) | Mean TTFT (s) | Cache hit | n |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `baseline` | — | 6471 | 34028 | 19.182 | — | 99.7% | 9 |
| `docs` | — | 49454 | 25844 | 14.421 | — | 100.0% | 9 |

## Per-question scores

| Question | `baseline` | `docs` |
| --- | ---: | ---: |
| When nesting an inner tbb::parallel_for inside an outer tbb:… | 84 | 83 |
| What is the difference between cancelling work via task_grou… | 76 | 78 |
| What does tbb::task_arena::constraints::max_threads_per_core… | 83 | 83 |
| In oneTBB, tasks are associated with a task_arena and a task… | 84 | 79 |
| How do I use tbb::info::core_types() and tbb::core_type_id w… | 52 | 58 |
| What happens in oneTBB if a body passed to tbb::parallel_for… | 84 | 82 |
| Why does a oneTBB parallel_for running inside tbb::this_task… | 73 | 59 |
| When using tbb::parallel_for with tbb::affinity_partitioner … | 82 | 80 |
| Why does a tbb::task_arena with max_concurrency set to N sti… | 66 | 68 |
