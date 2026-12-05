# Treatment-arm comparison — NumPy, scikit-learn and XGBoost on Intel Xeon

- Model: `claude-cli/haiku`
- Harness: `arms-runner`
- Plugin set: `none` (`sha256:e3b0c44298fc1c149afbf4c8996fb924`)
- Arms: `baseline`, `docs`
- Baseline arm: `baseline`
- Questions: 16

## Summary (avg aggregate score, 0–100)

| Arm | Avg | Δ vs baseline | n | Errors |
| --- | ---: | ---: | ---: | ---: |
| `baseline` | 78.5 | (baseline) | 16 | 0 |
| `docs` | 77.7 | -0.9 | 16 | 0 |

## Paired significance vs baseline

_Each arm is paired per question against `baseline`. p-values are Holm-Bonferroni-adjusted across the 1 treatment arm(s); **Sig.** uses the adjusted value. The 95% CI is not adjusted._

| Arm | Δ (paired) | 95% CI | Cohen's d_z | Effect | p | p (adj) | Sig. | n |
| --- | ---: | :---: | ---: | --- | ---: | ---: | :---: | ---: |
| `docs` | -0.9 | [-4.3, +2.7] | -0.13 | negligible | 0.6185 | 0.6185 | no | 16 |

## Cost & latency

| Arm | Cost (USD) | Prompt tok | Completion tok | Mean latency (s) | Mean TTFT (s) | Cache hit | n |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `baseline` | — | 12487 | 71208 | 21.593 | — | 99.7% | 16 |
| `docs` | — | 103840 | 59849 | 17.775 | — | 100.0% | 16 |

## Per-question scores

| Question | `baseline` | `docs` |
| --- | ---: | ---: |
| On an Intel Xeon server, what is the difference between inst… | 83 | 84 |
| On an Intel Xeon server, how does installing scikit-learn vi… | 66 | 82 |
| After calling patch_sklearn() from Intel Extension for Sciki… | 72 | 69 |
| What is scikit-learn-intelex, and when does calling patch_sk… | 76 | 81 |
| After running pip uninstall numpy scipy to replace the defau… | 80 | 75 |
| After installing scikit-learn and XGBoost alongside an MKL-l… | 82 | 76 |
| Why would I use mamba instead of conda to create an environm… | 81 | 83 |
| What is the Intel Extension for Scikit-learn (sklearnex) and… | 83 | 80 |
| On a dual-socket Xeon, how does NumPy's linalg.svd and linal… | 80 | 77 |
| When installing NumPy, scikit-learn and XGBoost into a mamba… | 74 | 82 |
| On a dual-socket Xeon, how does scikit-learn's RandomForestC… | 76 | 79 |
| On a dual-socket Xeon server, my scikit-learn RandomForestCl… | 81 | 73 |
| When installing NumPy via pip wheels (which bundle OpenBLAS)… | 82 | 77 |
| When setting OMP_NUM_THREADS, OPENBLAS_NUM_THREADS, MKL_NUM_… | 80 | 78 |
| When XGBoost (built against libgomp) and scikit-learn's Open… | 81 | 71 |
| When I install scikit-learn via `sudo apt install python3-sk… | 81 | 74 |
