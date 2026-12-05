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
| `baseline` | 74.2 | (baseline) | 9 | 0 |
| `docs` | 77.0 | +2.7 | 9 | 0 |

## Paired significance vs baseline

_Each arm is paired per question against `baseline`. p-values are Holm-Bonferroni-adjusted across the 1 treatment arm(s); **Sig.** uses the adjusted value. The 95% CI is not adjusted._

| Arm | Δ (paired) | 95% CI | Cohen's d_z | Effect | p | p (adj) | Sig. | n |
| --- | ---: | :---: | ---: | --- | ---: | ---: | :---: | ---: |
| `docs` | +2.7 | [-5.9, +10.6] | +0.25 | small | 0.4570 | 0.4570 | no | 9 |

## Cost & latency

| Arm | Cost (USD) | Prompt tok | Completion tok | Mean latency (s) | Mean TTFT (s) | Cache hit | n |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `baseline` | — | 6471 | 31091 | 17.310 | — | 33.0% | 9 |
| `docs` | — | 49454 | 23976 | 13.770 | — | 32.1% | 9 |

## Per-question scores

| Question | `baseline` | `docs` |
| --- | ---: | ---: |
| When nesting an inner tbb::parallel_for inside an outer tbb:… | 84 | 87 |
| What is the difference between cancelling work via task_grou… | 58 | 76 |
| What does tbb::task_arena::constraints::max_threads_per_core… | 84 | 85 |
| In oneTBB, tasks are associated with a task_arena and a task… | 85 | 74 |
| How do I use tbb::info::core_types() and tbb::core_type_id w… | 61 | 73 |
| What happens in oneTBB if a body passed to tbb::parallel_for… | 79 | 86 |
| Why does a oneTBB parallel_for running inside tbb::this_task… | 70 | 80 |
| When using tbb::parallel_for with tbb::affinity_partitioner … | 76 | 59 |
| Why does a tbb::task_arena with max_concurrency set to N sti… | 72 | 73 |
