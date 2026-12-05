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
| `baseline` | 72.0 | (baseline) | 9 | 0 |
| `docs` | 77.8 | +5.8 | 9 | 0 |

## Paired significance vs baseline

_Each arm is paired per question against `baseline`. p-values are Holm-Bonferroni-adjusted across the 1 treatment arm(s); **Sig.** uses the adjusted value. The 95% CI is not adjusted._

| Arm | Δ (paired) | 95% CI | Cohen's d_z | Effect | p | p (adj) | Sig. | n |
| --- | ---: | :---: | ---: | --- | ---: | ---: | :---: | ---: |
| `docs` | +5.8 | [+0.2, +13.9] | +0.58 | medium | 0.0352 | 0.0352 | yes | 9 |

## Cost & latency

| Arm | Cost (USD) | Prompt tok | Completion tok | Mean latency (s) | Mean TTFT (s) | Cache hit | n |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `baseline` | — | 6471 | 33025 | 19.002 | — | 99.7% | 9 |
| `docs` | — | 49454 | 27433 | 15.184 | — | 100.0% | 9 |

## Per-question scores

| Question | `baseline` | `docs` |
| --- | ---: | ---: |
| When nesting an inner tbb::parallel_for inside an outer tbb:… | 83 | 85 |
| What is the difference between cancelling work via task_grou… | 74 | 77 |
| What does tbb::task_arena::constraints::max_threads_per_core… | 81 | 89 |
| In oneTBB, tasks are associated with a task_arena and a task… | 72 | 80 |
| How do I use tbb::info::core_types() and tbb::core_type_id w… | 37 | 68 |
| What happens in oneTBB if a body passed to tbb::parallel_for… | 85 | 85 |
| Why does a oneTBB parallel_for running inside tbb::this_task… | 73 | 72 |
| When using tbb::parallel_for with tbb::affinity_partitioner … | 78 | 77 |
| Why does a tbb::task_arena with max_concurrency set to N sti… | 66 | 68 |
