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
| `baseline` | 74.1 | (baseline) | 10 | 0 |
| `docs` | 68.6 | -5.6 | 10 | 0 |

## Paired significance vs baseline

_Each arm is paired per question against `baseline`. p-values are Holm-Bonferroni-adjusted across the 1 treatment arm(s); **Sig.** uses the adjusted value. The 95% CI is not adjusted._

| Arm | Δ (paired) | 95% CI | Cohen's d_z | Effect | p | p (adj) | Sig. | n |
| --- | ---: | :---: | ---: | --- | ---: | ---: | :---: | ---: |
| `docs` | -5.6 | [-10.9, -0.8] | -0.77 | medium | 0.0254 | 0.0254 | yes | 10 |

## Cost & latency

| Arm | Cost (USD) | Prompt tok | Completion tok | Mean latency (s) | Mean TTFT (s) | Cache hit | n |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `baseline` | — | 7466 | 45870 | 22.206 | — | 39.2% | 10 |
| `docs` | — | 69926 | 32418 | 16.116 | — | 49.8% | 10 |

## Per-question scores

| Question | `baseline` | `docs` |
| --- | ---: | ---: |
| On Intel CPUs without native avx512_core_fp16 support, how d… | 58 | 64 |
| When I create a matmul primitive descriptor with f4_e2m1 wei… | 65 | 57 |
| Why does oneDNN's int8 convolution primitive require the wei… | 79 | 78 |
| When creating an int8 convolution primitive descriptor in on… | 74 | 72 |
| In oneDNN, what is the difference between using memory forma… | 81 | 76 |
| Why does oneDNN's int8 convolution on Intel CPUs without VNN… | 82 | 75 |
| After setting ONEDNN_MAX_CPU_ISA=AVX2 to force a lower ISA o… | 82 | 72 |
| On a Xeon server without AMX or avx512_core_bf16 support, wh… | 76 | 73 |
| What is the purpose of the ONEDNN_MAX_CPU_ISA environment va… | 80 | 58 |
| What is the difference between the ISA value returned by dnn… | 64 | 60 |
