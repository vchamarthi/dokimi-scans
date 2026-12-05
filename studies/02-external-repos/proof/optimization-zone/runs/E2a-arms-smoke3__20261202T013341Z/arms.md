# Treatment-arm comparison — NumPy, scikit-learn and XGBoost on Intel Xeon

- Model: `claude-cli/haiku`
- Harness: `arms-runner`
- Plugin set: `none` (`sha256:e3b0c44298fc1c149afbf4c8996fb924`)
- Arms: `baseline`, `docs`
- Baseline arm: `baseline`
- Questions: 3

## Summary (avg aggregate score, 0–100)

| Arm | Avg | Δ vs baseline | n | Errors |
| --- | ---: | ---: | ---: | ---: |
| `baseline` | 79.3 | (baseline) | 3 | 0 |
| `docs` | 72.5 | -6.7 | 3 | 0 |

## Paired significance vs baseline

_Each arm is paired per question against `baseline`. p-values are Holm-Bonferroni-adjusted across the 1 treatment arm(s); **Sig.** uses the adjusted value. The 95% CI is not adjusted._

| Arm | Δ (paired) | 95% CI | Cohen's d_z | Effect | p | p (adj) | Sig. | n |
| --- | ---: | :---: | ---: | --- | ---: | ---: | :---: | ---: |
| `docs` | -6.7 | [-inf, +inf] | -1.01 | large | 0.2500 | — | — | 3 |

## Cost & latency

| Arm | Cost (USD) | Prompt tok | Completion tok | Mean latency (s) | Mean TTFT (s) | Cache hit | n |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `baseline` | — | 2228 | 12801 | 20.246 | — | 0.0% | 3 |
| `docs` | — | 18896 | 7231 | 11.879 | — | 0.0% | 3 |

## Per-question scores

| Question | `baseline` | `docs` |
| --- | ---: | ---: |
| On an Intel Xeon server, what is the difference between inst… | 86 | 82 |
| On an Intel Xeon server, how does installing scikit-learn vi… | 83 | 81 |
| After calling patch_sklearn() from Intel Extension for Sciki… | 69 | 55 |
