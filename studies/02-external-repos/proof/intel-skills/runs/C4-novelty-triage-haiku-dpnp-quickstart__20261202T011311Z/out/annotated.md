# novelty: dpnp-quickstart × haiku

- **green** — carries knowledge the model did not have without this artifact
- **grey** — redundant: an atom the model already answered without this artifact (this wins over still_missing); or inert: no atom has a measured outcome, and one is judged inert or scaffolding (this wins over an unprobed useful atom)
- **red** — carries a conflicting atom, or one the artifact made the model get wrong
- **amber** — protected: a negation, version gate, ordering constraint or threshold
- **blue** — states something the model got wrong with and without it, and nothing it already knew: rephrase or promote it
- **plain** — carries atoms with no measured outcome and none judged inert or scaffolding (unprobed atoms judged useful, atoms the value judge did not answer for, or atoms outside a capped run's sample), so no colour is claimed
- **hatched** — not read: every extraction call for this span failed, so what it carries is unknown
- **dim** — no extracted atom — an upper bound on dead weight, not proof of it

`s0001` [empty/dim] 4t — # dpnp quickstart
`s0002` [empty/dim] 2t — ## Purpose
`s0003` [redundant/grey] 31t — Runs NumPy-style array operations on Intel CPUs and GPUs through `dpnp`, which ⏎ mirrors the NumPy API over SYCL device memory.
`s0004` [unscored/plain] 54t — Covers installation, SYCL device ⏎ selection with `dpctl`, moving one existing NumPy script or hot function onto a ⏎ device, falling back to NumPy for unimplemented APIs, and measuring whether the ⏎ move actually paid off.
`s0005` [unscored/plain] 25t — Prefer this over plain NumPy when the arrays are large and the work is math-heavy ⏎ on Intel hardware.
`s0006` [protected/amber] 28t prot=negation — Prefer plain NumPy when the arrays are small — `dpnp` has ⏎ dispatch overhead that a small array cannot amortize.
`s0007` [empty/dim] 6t — ## When to Use This Skill
`s0008` [empty/dim] 5t — Use this skill when:
`s0009` [protected/amber] 19t prot=ordering — - The user is trying `dpnp` for the first time on Intel CPU or GPU execution.
`s0010` [empty/dim] 36t — - The user asks whether a NumPy hot path, one script or one function, can run on ⏎   an Intel GPU, and how to check it still gives the same answer.
`s0011` [empty/dim] 20t — - The user needs to check a `dpnp` install, or which SYCL device will be used.
`s0012` [empty/dim] 20t — - The user wants to force the CPU (or one GPU), in code or without changing it.
`s0013` [empty/dim] 12t — - The user wants to compare `dpnp` against NumPy.
`s0014` [protected/amber] 55t prot=ordering — Porting a whole NumPy or CuPy codebase, or checking which NumPy calls `dpnp` ⏎ implements, is `dpnp-migration`; an error that ⏎ appears after the port, such as a NumPy API `dpnp` does not implement, is ⏎ `dpnp-troubleshooting`.
`s0015` [empty/dim] 4t — Use `dpnp` for:
`s0016` [added/green] 8t — - Large arrays (>10,000 elements)
`s0017` [unscored/plain] 14t — - Math-heavy operations (linear algebra, FFT, reductions)
`s0018` [unscored/plain] 7t — - Intel CPU/GPU acceleration
`s0019` [empty/dim] 13t — Do **not** use this skill — stick with NumPy — for:
`s0020` [added/green] 8t — - Small arrays (<1,000 elements)
`s0021` [unscored/plain] 4t — - I/O operations
`s0022` [unscored/plain] 8t — - APIs not yet implemented in dpnp
`s0023` [empty/dim] 4t — ## Quick Start
`s0024` [added/green] 18t prot=ordering — Run this first to confirm the environment before changing any user code.
`s0025` [redundant/grey] 73t — ```bash ⏎ # Conda (officially recommended) ⏎ conda install -c https://software.repos.intel.com/python/conda -c conda-forge --override-channels dpnp ⏎  ⏎ # Alternative: pip (may have native dependency issues) ⏎ pip install dpnp ⏎  ⏎ # verify installation ⏎ python -c "import dpnp; print(dpnp.__version__)" ⏎ ```
`s0026` [protected/amber] 15t prot=ordering — Then confirm which device the arrays will actually land on:
`s0027` [unscored/plain] 32t — ```python ⏎ import dpctl ⏎ import dpnp as np ⏎  ⏎ print(dpctl.select_default_device()) ⏎  ⏎ x = np.arange(100_000) ⏎ print(x.sycl_device) ⏎ ```
`s0028` [redundant/grey] 6t — Report what this prints.
`s0029` [protected/amber] 30t prot=negation — Do not claim GPU execution if the output shows a CPU ⏎ device — the default SYCL device is the GPU only when one is visible.
`s0030` [empty/dim] 6t — ## Implementation Guide
`s0031` [empty/dim] 20t — 1. **Confirm the environment** — install and print the device, as in Quick Start.
`s0032` [unscored/plain] 20t — 2. **Swap the import.** `dpnp` is a drop-in NumPy replacement for the covered API:
`s0033` [unscored/plain] 57t — ```python ⏎    # Drop-in NumPy replacement ⏎    import dpnp as np ⏎  ⏎    # Create arrays ⏎    x = np.array([1, 2, 3, 4]) ⏎    y = np.arange(1000000) ⏎  ⏎    # Operations work like NumPy ⏎    result = np.sum(y) ⏎    dot_product = np.dot(x, x) ⏎    ```
`s0034` [redundant/grey] 26t — 3. **Port the hot path.** Array creation, reductions, and linear algebra keep ⏎    their NumPy spelling:
`s0035` [redundant/grey] 80t — ```python ⏎    import dpnp as np ⏎  ⏎    # Array creation ⏎    a = np.zeros((100, 100)) ⏎    b = np.ones(1000) ⏎    c = np.linspace(0, 10, 100) ⏎  ⏎    # Math operations ⏎    sum_val = np.sum(a) ⏎    mean_val = np.mean(b) ⏎    std_val = np.std(c) ⏎  ⏎    # Linear algebra ⏎    mat = np.random.randn(100, 100) ⏎    result = np.dot(mat, mat.T) ⏎    ```
`s0036` [redundant/grey] 50t — 4. **Add fallbacks for uncovered APIs.** `dpnp` implements a subset of NumPy, and ⏎    coverage is per-parameter, not just per-function. Check with `dir(dpnp)` or the ⏎    documentation, and guard the call:
`s0037` [unscored/plain] 88t — ```python ⏎    import dpnp ⏎    import numpy as np ⏎  ⏎    def safe_unique(x): ⏎        try: ⏎            return dpnp.unique(x) ⏎        except (NotImplementedError, AttributeError, TypeError): ⏎            if not isinstance(x, dpnp.ndarray): ⏎                return np.unique(x) ⏎            return dpnp.asarray(np.unique(dpnp.asnumpy(x)), sycl_queue=x.sycl_queue) ⏎    ```
`s0038` [redundant/grey] 15t — `AttributeError` covers a function `dpnp` lacks altogether.
`s0039` [unscored/plain] 24t — The NumPy result ⏎    goes back to `x`'s queue, so it combines with `x` as the `dpnp` result would.
`s0040` [protected/amber] 102t prot=ordering — 5. **Convert at API boundaries, not inside loops.** Use `dpnp.asnumpy()` when a ⏎    downstream library needs a NumPy array. Pandas, scikit-learn, and many ⏎    NumPy-based libraries usually expect NumPy arrays: use `dpnp` for the numeric ⏎    hot path, then convert once with `asnumpy()` before calling host-oriented ⏎    libraries. Repeated device-to-host copies inside tight loops can erase ⏎    acceleration gains.
`s0041` [protected/amber] 101t prot=ordering — 6. **Constrain the device when the code must be portable.** There is no ambient ⏎    current-device setting and no context manager to enter — placement is an argument ⏎    at construction. Inspect what is visible with `dpctl`, then pin allocation with ⏎    `device=` or by reusing an existing array's queue, when the same code runs across ⏎    workstations, containers, and cloud VMs with different SYCL devices:
`s0042` [redundant/grey] 81t — ```python ⏎    import dpctl ⏎    import dpnp ⏎  ⏎    print([d.filter_string for d in dpctl.get_devices()])   # what is actually there ⏎  ⏎    x = dpnp.arange(100_000, device="cpu")                  # pin this array ⏎    print(x.sycl_device) ⏎  ⏎    y = dpnp.zeros(x.size, sycl_queue=x.sycl_queue)         # keep the next one beside it ⏎    ```
`s0043` [protected/amber] 26t prot=ordering — To restrict the whole program without changing its code, set ⏎    `ONEAPI_DEVICE_SELECTOR` before it starts.
`s0044` [protected/amber] 34t prot=ordering — The SYCL runtime then only sees the ⏎    devices the selector names, so the default device and every `device=` lookup ⏎    resolve among them:
`s0045` [unscored/plain] 68t — ```bash ⏎    ONEAPI_DEVICE_SELECTOR='*:cpu' python my_script.py           # CPU only ⏎    ONEAPI_DEVICE_SELECTOR=level_zero:1 python my_script.py       # second Level Zero device only ⏎    ONEAPI_DEVICE_SELECTOR='*:cpu' python -c "import dpctl; print(dpctl.get_devices())" ⏎    ```
`s0046` [protected/amber] 34t prot=ordering — Write the CPU selector as `'*:cpu'`, not `opencl:cpu`: after `pip install ⏎    dpnp`, naming the OpenCL backend can leave no device at all.
`s0047` [unscored/plain] 40t — The last line ⏎    shows what the selector leaves visible; `dpctl.get_devices()` works wherever ⏎    dpnp imports, where `sycl-ls` is often missing from pip installs.
`s0048` [protected/amber] 28t prot=negation — The selector ⏎    replaced the older `SYCL_DEVICE_FILTER`, which no longer has an effect on ⏎    current runtimes.
`s0049` [protected/amber] 42t prot=negation,version_gate — Code that also runs under a selector should name a device by ⏎    type (`device="gpu"`) rather than by index, since the devices left visible may ⏎    not keep their numbers.
`s0050` [unscored/plain] 15t — Print `x.sycl_device` once to confirm the selector ⏎    took.
`s0051` [protected/amber] 38t prot=ordering — 7. **Validate, then measure.** Compare against NumPy with ⏎    `numpy.testing.assert_allclose()` for critical math before making any ⏎    performance claim.
`s0052` [empty/dim] 4t — ## Performance
`s0053` [added/green] 14t — No verified benchmark numbers ship with this skill yet.
`s0054` [protected/amber] 22t prot=negation — Do not state a speedup ⏎ that measurement in the user's own environment does not support.
`s0055` [empty/dim] 3t — To measure:
`s0056` [protected/amber] 18t prot=negation,ordering — - Warm up once before timing, to avoid measuring first-run compilation.
`s0057` [added/green] 128t prot=ordering — - Wait for the device before stopping the timer: kernels are submitted ⏎   asynchronously, so call `result.sycl_queue.wait()` first. Code that ends by ⏎   copying the result to the host with `dpnp.asnumpy()`, or by printing it or ⏎   turning it into a Python number or list (`float()`, `.item()`, `.tolist()`), ⏎   needs no extra wait: that copy waits for the kernels itself. NumPy does not ⏎   copy it implicitly: a NumPy call that converts its argument to a NumPy array, ⏎   such as saving it to a file, raises `TypeError`.
`s0058` [unscored/plain] 14t — - Compare against NumPy with the same inputs and dtype.
`s0059` [unscored/plain] 19t — - Profile end-to-end pipelines, including conversions and host-library calls.
`s0060` [empty/dim] 6t — ## Gotchas & Limitations
`s0061` [protected/amber] 22t prot=ordering — - **First run is slow**: JIT compilation happens on first execution. Time the second run.
`s0062` [redundant/grey] 22t — - **Not all NumPy APIs available**: Check compatibility with `dir(dpnp)` or documentation.
`s0063` [protected/amber] 26t prot=negation — - **Data transfer cost**: Converting between dpnp and NumPy arrays has overhead. Avoid in tight loops.
`s0064` [unscored/plain] 25t — - **Small arrays slower**: dpnp has dispatch overhead. Use NumPy for small arrays (<1,000 elements).
`s0065` [redundant/grey] 44t — - **Parameter-level gaps**: a function existing in `dpnp` does not mean every ⏎   NumPy keyword argument is accepted — `TypeError` on an unexpected keyword is the ⏎   common symptom.
`s0066` [redundant/grey] 38t — - **Device assumptions**: the default SYCL device is whatever is visible. Code that ⏎   works on a GPU workstation can land on CPU in CI without erroring.
`s0067` [added/green] 86t — - **Which devices it runs on**: the ones the oneAPI DPC++ compiler supports. Its ⏎   2026 release notes list Intel UHD Graphics for 11th generation processors or ⏎   newer, Iris Xe, Arc, Server GPU, and Data Center GPU Flex and Max Series, and ⏎   Intel Core, Core Ultra, Xeon and Xeon Scalable processors. Check the notes of ⏎   the installed release.
`s0068` [empty/dim] 3t — ## References
`s0069` [empty/dim] 6t — | File | Load it when |
`s0070` [empty/dim] 2t — |---|---|
`s0071` [unscored/plain] 58t — | [`references/official-sources.md`](references/official-sources.md) | you need to check a claim against upstream documentation — API coverage for a given release, install prerequisites, or which `dpnp` version implements a function |
`s0072` [redundant/grey] 25t — Two questions in this skill should not be answered from memory, and this is where ⏎ they get answered:
`s0073` [redundant/grey] 38t — **is this NumPy API covered** (coverage is per keyword argument ⏎ and changes between releases) and **is this package available for the user's ⏎ platform**.
