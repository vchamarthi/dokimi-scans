# novelty: mkl-extension-advisor × haiku

- **green** — carries knowledge the model did not have without this artifact
- **grey** — redundant: an atom the model already answered without this artifact (this wins over still_missing); or inert: no atom has a measured outcome, and one is judged inert or scaffolding (this wins over an unprobed useful atom)
- **red** — carries a conflicting atom, or one the artifact made the model get wrong
- **amber** — protected: a negation, version gate, ordering constraint or threshold
- **blue** — states something the model got wrong with and without it, and nothing it already knew: rephrase or promote it
- **plain** — carries atoms with no measured outcome and none judged inert or scaffolding (unprobed atoms judged useful, atoms the value judge did not answer for, or atoms outside a capped run's sample), so no colour is claimed
- **hatched** — not read: every extraction call for this span failed, so what it carries is unknown
- **dim** — no extracted atom — an upper bound on dead weight, not proof of it

`s0001` [empty/dim] 6t — # MKL extension advisor
`s0002` [empty/dim] 2t — ## Purpose
`s0003` [unscored/plain] 36t — Given NumPy or SciPy code, decides whether `mkl_fft`, `mkl_random`, or `mkl_umath` ⏎ apply to it, and presents verified changes with short reasons.
`s0004` [added/green] 7t — A fit check, not a ⏎ profiler.
`s0005` [unscored/plain] 11t — The judgement runs on two independent axes:
`s0006` [unscored/plain] 18t — - **Install** — which numpy binary is present and what it links against.
`s0007` [unscored/plain] 32t — - **Runtime** — whether call sites dispatch to oneMKL, which is set either by an ⏎   activation call or by build-level pre-wiring.
`s0008` [unscored/plain] 8t — They are genuinely independent.
`s0009` [redundant/grey] 47t — An MKL-backed BLAS says nothing about FFT: numpy's ⏎ FFT is bundled pocketfft with no BLAS linkage, so `threadpool_info()` can report ⏎ `mkl` while `np.fft.fft.__module__` is still `numpy.fft`.
`s0010` [unscored/plain] 10t — The reverse inference is just as wrong.
`s0011` [added/green] 56t prot=ordering — An `mkl` entry in the threadpool does not ⏎ prove numpy's BLAS is MKL — importing any `mkl_*` extension loads oneMKL into the ⏎ process, so a stock OpenBLAS numpy reports `['mkl', 'openblas', 'openmp']` after ⏎ `import mkl_fft`.
`s0012` [unscored/plain] 16t — For the BLAS question read `np.__config__.show()`, not the pool.
`s0013` [empty/dim] 6t — ## When to Use This Skill
`s0014` [empty/dim] 5t — Use this skill when:
`s0015` [unscored/plain] 20t — - The user asks whether the MKL extensions apply to a snippet, file, or codebase.
`s0016` [unscored/plain] 28t — - Code calls `np.fft.*`, `scipy.fft.*`, `scipy.fftpack.*`, `np.random.*`, or ⏎   element-wise math ufuncs on arrays.
`s0017` [unscored/plain] 21t — - An environment has to be checked for whether these extensions are already active.
`s0018` [added/green] 20t — - An install has to be repaired so the extensions or the SciPy FFT backend work.
`s0019` [unscored/plain] 26t — - The numerical effect of patching matters, because the code has exact-output tests ⏎   or golden files.
`s0020` [added/green] 32t — Do **not** use this skill for GPU work, for non-Intel CPUs, for `mkl-service` ⏎ thread tuning, or as a source of speedup figures.
`s0021` [empty/dim] 4t — ## Quick Start
`s0022` [protected/amber] 12t prot=ordering — Read the environment before advising anything:
`s0023` [unscored/plain] 10t — ```bash ⏎ python scripts/probe_env.py ⏎ ```
`s0024` [added/green] 40t — It prints one JSON object: whether numpy is MKL-backed, whether each surface is ⏎ patched, how FFT got wired, which packages are importable, and any blocking gaps.
`s0025` [added/green] 16t prot=negation — It is read-only — it never patches, never times, never writes.
`s0026` [protected/amber] 18t prot=negation — If it cannot be run, ⏎ each reference carries an equivalent probe snippet.
`s0027` [protected/amber] 10t prot=ordering — Then read the state, not the installer:
`s0028` [redundant/grey] 30t — `np.fft.fft.__module__` for whether FFT is ⏎ live, `is_patched()` for how it got that way, `u.sin.types` for umath coverage.
`s0029` [empty/dim] 6t — ## Implementation Guide
`s0030` [unscored/plain] 29t — 1. **Take the input** — a snippet, function, file, or codebase — and scan every ⏎    call site, categorizing each one:
`s0031` [empty/dim] 6t — | Call site | Surface |
`s0032` [empty/dim] 2t — |---|---|
`s0033` [unscored/plain] 15t — | `np.fft.*`, `scipy.fft.*`, `scipy.fftpack.*` | `mkl_fft` |
`s0034` [unscored/plain] 18t — | `np.random.*`, `RandomState`, `default_rng`/`Generator` | `mkl_random` |
`s0035` [unscored/plain] 13t — | element-wise math ufuncs on arrays | `mkl_umath` |
`s0036` [added/green] 125t — 2. **Load only the references the code implicates.** One per distinct surface ⏎    found, and none for a surface the code does not use: ⏎    [`references/mkl_fft.md`](references/mkl_fft.md) for transforms, the SciPy ⏎    backend, activation and proof; ⏎    [`references/mkl_random.md`](references/mkl_random.md) for the covered API, the ⏎    reproducibility hazard and parallel streams; ⏎    [`references/mkl_umath.md`](references/mkl_umath.md) for the coverage probe, the ⏎    eligibility gates and thread safety.
`s0037` [protected/amber] 54t prot=ordering — 3. **Establish the install axis once** with `scripts/probe_env.py`, shared by all ⏎    surfaces. Do this before judging any call site — the answer for a build-wired ⏎    numpy is different from the answer for a stock one.
`s0038` [protected/amber] 136t prot=negation — 4. **Judge each call site against the loaded reference.** Does that extension cover ⏎    this call and this usage? Decide fit, including an honest no. When shape or ⏎    contiguity is not knowable from the code, do not guess and do not time code to ⏎    discover it: ask for typical shapes, read the config, or instrument the call ⏎    site. Failing that, answer conditionally on the gate — "worth patching only if ⏎    the inner dimension is well above the transcendental threshold; at or below it ⏎    the vector kernel never runs, so expect no speedup."
`s0039` [protected/amber] 48t prot=negation — 5. **Collect the applicable sites**: location, the call, the minimal change, and ⏎    the one-line reason it helps *this* code. Do not add a redundant patch to a ⏎    surface that is already wired.
`s0040` [added/green] 24t prot=negation,ordering — 6. **Confirm the whole input was scanned** before presenting. Do not stop at the ⏎    first hit.
`s0041` [added/green] 146t prot=negation — 7. **Present the result.** With suggestions: grouped by location, each with a diff ⏎    or code block and a short reason, plus the install commands if packages are ⏎    missing, the proof step per surface, and the `mkl_random` confirmation gate. If ⏎    the code has exact-output tests or golden files, flag the numerical effect — ⏎    none of the three is a bitwise drop-in. With no suggestions: say so plainly and ⏎    why (only uncovered ufuncs, only the `Generator` API, only sub-threshold arrays, ⏎    only strided views, only FFT helpers, or nothing MKL-relevant). Do not invent a ⏎    benefit.
`s0042` [protected/amber] 42t prot=version_gate,ordering — 8. **Apply only on confirmation.** Show suggestions first and edit after the user ⏎    agrees. `mkl_random` needs an explicit yes every time, because it changes ⏎    results.
`s0043` [protected/amber] 20t prot=ordering — 9. **Repair the install when a package is missing.** conda, Intel channel first:
`s0044` [added/green] 50t — ```bash ⏎    conda install -c https://software.repos.intel.com/python/conda \ ⏎      -c conda-forge --override-channels \ ⏎      "blas=*=*_intelmkl" numpy scipy mkl_fft mkl_random mkl_umath mkl-service ⏎    ```
`s0045` [unscored/plain] 12t — pip, with Intel's index as the *primary* index:
`s0046` [unscored/plain] 52t — ```bash ⏎    pip install --index-url https://software.repos.intel.com/python/pypi \ ⏎      numpy scipy mkl_fft mkl_random mkl_umath mkl-service ⏎    pip install threadpoolctl   # not mirrored on Intel's index ⏎    ```
`s0047` [added/green] 11t — Use `--index-url`, not `--extra-index-url`:
`s0048` [unscored/plain] 47t — Intel's index is a partial mirror ⏎    and pip takes the highest version across indexes, so an extra index lets the ⏎    stock PyPI numpy win — and which numpy wins decides what is build-wired.
`s0049` [empty/dim] 4t — ## Performance
`s0050` [redundant/grey] 38t — **Static analysis decides eligibility; measurement decides benefit.** Whether a ⏎ call site dispatches at all is answerable from the code plus the gates.
`s0051` [unscored/plain] 23t — How much ⏎ faster it runs is not — that depends on both builds, the thread count, and the CPU.
`s0052` [unscored/plain] 22t — So this skill states no speedup figures of its own, and neither should an agent ⏎ using it.
`s0053` [unscored/plain] 13t — Measurement is not illegitimate, it is the next step.
`s0054` [unscored/plain] 8t — Once eligibility is ⏎ established:
`s0055` [redundant/grey] 34t — - Point the user at measurement on their own hardware; upstream ships benchmark ⏎   suites precisely because the answer varies per machine.
`s0056` [unscored/plain] 30t — - Compare a warmed-up run of the same code with the surface patched and unpatched, ⏎   at the shapes the code actually uses.
`s0057` [protected/amber] 46t prot=negation — - Never use a stopwatch to discover a fact that can be read — shape, dtype, ⏎   contiguity. Instrumenting a call site to log the inner-loop length is a good ⏎   answer, and so is asking.
`s0058` [protected/amber] 36t prot=negation — - Do **not** claim a sub-threshold regression. It is unsupported and ⏎   build-dependent. If the user supplies measured numbers, reason about those.
`s0059` [empty/dim] 6t — ## Gotchas & Limitations
`s0060` [unscored/plain] 53t — - **Proof of "FFT active" is `np.fft.fft.__module__`, not `is_patched()`.** On a ⏎   build-wired numpy, FFT is live while the patch counter still reads zero. Read ⏎   together, the pair tells you *how* it was wired.
`s0061` [added/green] 76t prot=negation,ordering — - **An Intel-built numpy arrives build-wired**, dispatching FFT and umath to MKL ⏎   before any activation call. That wiring lives in the numpy recipe, which rebinds ⏎   the `numpy/fft` globals directly and never touches the patch counter. A ⏎   conda-forge or stock-PyPI numpy leaves the extensions dormant.
`s0062` [protected/amber] 99t prot=negation — - **The numpy build is not the only thing that wires a process.** `mkl_fft`'s CLI ⏎   can install a persistent `.pth` patch that applies at every interpreter start, ⏎   invisible to `pip list`; a `sitecustomize.py` variant does the same; and an ⏎   earlier import in the same process may already have patched. Read runtime state ⏎   — never infer it from the installer, the channel, or a version string.
`s0063` [added/green] 98t prot=negation — - **`mkl-service` is not optional for the SciPy FFT backend.** It provides the ⏎   `mkl` module that the backend imports at module level, and the guard means the ⏎   backend disappears *silently* without it rather than raising. `scipy` is required ⏎   for that same backend even if the code only touches `np.fft` today. Outside that, ⏎   `mkl-service` is a thread-control API with no patch surface.
`s0064` [protected/amber] 15t prot=negation — - **A BLAS selector constrains BLAS only**, never FFT wiring.
`s0065` [added/green] 37t — - **Call activation functions on the top-level package** (`import mkl_fft; ⏎   mkl_fft.patch_numpy_fft()`). No private submodules, no invented names.
`s0066` [protected/amber] 26t prot=negation — - **Reason only from the code the user gave you.** Do not claim to have found ⏎   something in a document.
`s0067` [added/green] 71t — - **Dispatch thresholds may be cited, but they are private `#define`s, not API.** ⏎   Withholding them produces wrong advice; quoting them from memory produces stale ⏎   advice. Read them from the installed build and say which build, or express the ⏎   answer as a gate the user can check.
`s0068` [unscored/plain] 76t — - **Every fact stated should be one the environment can confirm.** These packages ⏎   move: APIs get added, thresholds change, coverage grows, docs lag source, ⏎   channels shift. Prefer "check `u.sin.types`" over a dtype list. A fact with a ⏎   probe attached stays true; a fact with a version attached expires.
`s0069` [added/green] 74t prot=negation — - If Intel's servers are unreachable, the extensions are on public PyPI and most ⏎   are on conda-forge. Coverage is not uniform across the family or stable over ⏎   time, so check per package rather than assuming parity — and any fallback install ⏎   pairs with a stock numpy, so nothing is build-wired.
`s0070` [empty/dim] 3t — ## References
`s0071` [empty/dim] 6t — | File | Load it when |
`s0072` [empty/dim] 2t — |---|---|
`s0073` [unscored/plain] 35t — | [`scripts/probe_env.py`](scripts/probe_env.py) | you need the install and runtime axes for the current environment in one read-only call |
`s0074` [unscored/plain] 28t — | [`references/mkl_fft.md`](references/mkl_fft.md) | the code touches `np.fft`, `scipy.fft`, or `scipy.fftpack` |
`s0075` [unscored/plain] 30t — | [`references/mkl_random.md`](references/mkl_random.md) | the code touches `np.random`, `RandomState`, or `default_rng` |
`s0076` [added/green] 28t — | [`references/mkl_umath.md`](references/mkl_umath.md) | the code applies element-wise math ufuncs to arrays |
`s0077` [unscored/plain] 46t — | [`references/official-sources.md`](references/official-sources.md) | you need the current install channels, the documented activation API, or the coverage of an installed release |
`s0078` [protected/amber] 13t prot=negation — Two things here must never be answered from memory:
`s0079` [redundant/grey] 45t — **the coverage of the ⏎ installed build** (read it from `types`, `__module__`, and `is_patched()`) and ⏎ **the current install channels and package names**, which have already changed.
