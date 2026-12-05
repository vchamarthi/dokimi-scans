# F-005 `--reps N` and majority vote for repo reach (feature)

**Why:** a single Haiku answer per cell carries copy errors and chatty answers (warnings "answered with N words besides tokens", "unknown tokens" in mkl_umath, mkl_fft, dpnp, sklearnex runs). One call per cell cannot tell noise from behaviour.
**Design:** `--reps N` (default 1) runs each scenario N times; a cell's class is the majority, with the per-rep classes kept in records and an `agreement` value. `--confirm-surprises` re-runs only cells whose class contradicts the harness profile's declared rules (e.g. a T on a file under the harness's size limit, a nested file loading outside its subtree). Cheap: only odd cells are repeated.
**Test:** stub harness with scripted per-rep answers; assert majority and agreement; assert confirm only re-runs contradicted cells.
