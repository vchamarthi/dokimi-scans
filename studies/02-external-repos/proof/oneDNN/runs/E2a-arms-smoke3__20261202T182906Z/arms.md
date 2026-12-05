# Treatment-arm comparison — oneDNN deep learning primitives library

- Model: `claude-cli/haiku`
- Harness: `arms-runner`
- Plugin set: `none` (`sha256:e3b0c44298fc1c149afbf4c8996fb924`)
- Arms: `baseline`, `docs`
- Baseline arm: `baseline`
- Questions: 3

## Summary (avg aggregate score, 0–100)

| Arm | Avg | Δ vs baseline | n | Errors |
| --- | ---: | ---: | ---: | ---: |
| `baseline` | 61.5 | (baseline) | 3 | 0 |
| `docs` | 65.5 | +4.0 | 3 | 0 |

## Paired significance vs baseline

_Each arm is paired per question against `baseline`. p-values are Holm-Bonferroni-adjusted across the 1 treatment arm(s); **Sig.** uses the adjusted value. The 95% CI is not adjusted._

| Arm | Δ (paired) | 95% CI | Cohen's d_z | Effect | p | p (adj) | Sig. | n |
| --- | ---: | :---: | ---: | --- | ---: | ---: | :---: | ---: |
| `docs` | +4.0 | [-inf, +inf] | +0.43 | small | 0.7500 | — | — | 3 |

## Cost & latency

| Arm | Cost (USD) | Prompt tok | Completion tok | Mean latency (s) | Mean TTFT (s) | Cache hit | n |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `baseline` | — | 2222 | 12992 | 21.285 | — | 0.0% | 3 |
| `docs` | — | 20398 | 11141 | 18.388 | — | 0.0% | 3 |

## Per-question scores

| Question | `baseline` | `docs` |
| --- | ---: | ---: |
| On Intel CPUs without native avx512_core_fp16 support, how d… | 49 | 61 |
| When I create a matmul primitive descriptor with f4_e2m1 wei… | 53 | 59 |
| Why does oneDNN's int8 convolution primitive require the wei… | 82 | 76 |
