# Treatment-arm comparison — oneDNN deep learning primitives library

- Model: `claude-cli/haiku`
- Harness: `arms-runner`
- Plugin set: `none` (`sha256:e3b0c44298fc1c149afbf4c8996fb924`)
- Arms: `baseline`, `docs`
- Baseline arm: `baseline`
- Questions: 10

## Summary (avg aggregate score, 0–100)

| Arm | Avg | Δ vs baseline | n | Errors |
| --- | ---: | ---: | ---: | ---: |
| `baseline` | 68.1 | (baseline) | 10 | 0 |
| `docs` | 67.6 | -0.5 | 10 | 0 |

## Paired significance vs baseline

_Each arm is paired per question against `baseline`. p-values are Holm-Bonferroni-adjusted across the 1 treatment arm(s); **Sig.** uses the adjusted value. The 95% CI is not adjusted._

| Arm | Δ (paired) | 95% CI | Cohen's d_z | Effect | p | p (adj) | Sig. | n |
| --- | ---: | :---: | ---: | --- | ---: | ---: | :---: | ---: |
| `docs` | -0.5 | [-7.5, +6.5] | -0.05 | negligible | 0.8926 | 0.8926 | no | 10 |

## Cost & latency

| Arm | Cost (USD) | Prompt tok | Completion tok | Mean latency (s) | Mean TTFT (s) | Cache hit | n |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `baseline` | — | 7466 | 47506 | 23.334 | — | 99.7% | 10 |
| `docs` | — | 69926 | 34234 | 17.032 | — | 79.2% | 10 |

## Per-question scores

| Question | `baseline` | `docs` |
| --- | ---: | ---: |
| On Intel CPUs without native avx512_core_fp16 support, how d… | 51 | 56 |
| When I create a matmul primitive descriptor with f4_e2m1 wei… | 55 | 52 |
| Why does oneDNN's int8 convolution primitive require the wei… | 77 | 74 |
| When creating an int8 convolution primitive descriptor in on… | 60 | 75 |
| In oneDNN, what is the difference between using memory forma… | 70 | 79 |
| Why does oneDNN's int8 convolution on Intel CPUs without VNN… | 71 | 55 |
| After setting ONEDNN_MAX_CPU_ISA=AVX2 to force a lower ISA o… | 63 | 69 |
| On a Xeon server without AMX or avx512_core_bf16 support, wh… | 73 | 69 |
| What is the purpose of the ONEDNN_MAX_CPU_ISA environment va… | 80 | 80 |
| What is the difference between the ISA value returned by dnn… | 82 | 70 |
