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
| `baseline` | 70.9 | (baseline) | 10 | 0 |
| `docs` | 68.9 | -2.0 | 10 | 0 |

## Paired significance vs baseline

_Each arm is paired per question against `baseline`. p-values are Holm-Bonferroni-adjusted across the 1 treatment arm(s); **Sig.** uses the adjusted value. The 95% CI is not adjusted._

| Arm | Δ (paired) | 95% CI | Cohen's d_z | Effect | p | p (adj) | Sig. | n |
| --- | ---: | :---: | ---: | --- | ---: | ---: | :---: | ---: |
| `docs` | -2.0 | [-6.1, +2.1] | -0.34 | small | 0.3066 | 0.3066 | no | 10 |

## Cost & latency

| Arm | Cost (USD) | Prompt tok | Completion tok | Mean latency (s) | Mean TTFT (s) | Cache hit | n |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `baseline` | — | 7466 | 50414 | 24.100 | — | 90.2% | 10 |
| `docs` | — | 69926 | 30327 | 15.062 | — | 80.2% | 10 |

## Per-question scores

| Question | `baseline` | `docs` |
| --- | ---: | ---: |
| On Intel CPUs without native avx512_core_fp16 support, how d… | 61 | 52 |
| When I create a matmul primitive descriptor with f4_e2m1 wei… | 58 | 59 |
| Why does oneDNN's int8 convolution primitive require the wei… | 72 | 80 |
| When creating an int8 convolution primitive descriptor in on… | 71 | 72 |
| In oneDNN, what is the difference between using memory forma… | 78 | 72 |
| Why does oneDNN's int8 convolution on Intel CPUs without VNN… | 77 | 67 |
| After setting ONEDNN_MAX_CPU_ISA=AVX2 to force a lower ISA o… | 72 | 74 |
| On a Xeon server without AMX or avx512_core_bf16 support, wh… | 73 | 67 |
| What is the purpose of the ONEDNN_MAX_CPU_ISA environment va… | 82 | 78 |
| What is the difference between the ISA value returned by dnn… | 64 | 68 |
