# novelty: vllm-xeon-cpu × haiku

- **green** — carries knowledge the model did not have without this artifact
- **grey** — redundant: an atom the model already answered without this artifact (this wins over still_missing); or inert: no atom has a measured outcome, and one is judged inert or scaffolding (this wins over an unprobed useful atom)
- **red** — carries a conflicting atom, or one the artifact made the model get wrong
- **amber** — protected: a negation, version gate, ordering constraint or threshold
- **blue** — states something the model got wrong with and without it, and nothing it already knew: rephrase or promote it
- **plain** — carries atoms with no measured outcome and none judged inert or scaffolding (unprobed atoms judged useful, atoms the value judge did not answer for, or atoms outside a capped run's sample), so no colour is claimed
- **hatched** — not read: every extraction call for this span failed, so what it carries is unknown
- **dim** — no extracted atom — an upper bound on dead weight, not proof of it

`s0001` [empty/dim] 6t — # vLLM on Intel Xeon CPUs
`s0002` [protected/amber] 6t prot=version_gate — - **Skill version**: 1.1
`s0003` [added/green] 9t prot=version_gate — - **Tested against vLLM**: `v0.20.2`
`s0004` [protected/amber] 7t prot=version_gate — - **Minimum vLLM**: `v0.17.0`
`s0005` [protected/amber] 4t prot=ordering — ## Upstream First
`s0006` [redundant/grey] 14t — Intel upstreams Xeon CPU optimizations directly to vLLM.
`s0007` [unscored/plain] 32t — This skill encodes deployment, tuning, validation, and a short benchmarking walkthrough — always consult upstream for the latest:
`s0008` [unscored/plain] 24t — - [vLLM CPU installation guide](https://docs.vllm.ai/en/stable/getting_started/installation/cpu/)
`s0009` [unscored/plain] 12t — - [vLLM SLM/LLM Recipes](https://recipes.vllm.ai/)
`s0010` [unscored/plain] 23t — - [vLLM optimization and tuning](https://docs.vllm.ai/en/stable/configuration/optimization/)
`s0011` [unscored/plain] 19t — - [vLLM bench serve CLI](https://docs.vllm.ai/en/latest/cli/bench/serve.html)
`s0012` [empty/dim] 4t — ## When to Use
`s0013` [empty/dim] 10t — Invoke this skill when the user wants to:
`s0014` [added/green] 13t — - Deploy or serve vLLM on an Intel Xeon CPU (no GPU).
`s0015` [unscored/plain] 21t — - Tune CPU-serving performance knobs (KV cache, OMP bind, batched tokens, num seqs).
`s0016` [protected/amber] 17t prot=ordering — - Validate Xeon hardware (AMX flags, NUMA topology) before deploying.
`s0017` [unscored/plain] 16t — - Run a minimal CPU benchmark to measure TTFT / TPOT / throughput.
`s0018` [protected/amber] 57t prot=negation — **Do not use** for GPU vLLM, model training, deep quantization tuning, model selection (point users at the [Intel Xeon AI Performance Advisor](https://xeonprocessoradvisor.intel.com/csp-ai-performance-advisor)), or non-Xeon CPUs.
`s0019` [empty/dim] 4t — ## Prerequisites
`s0020` [empty/dim] 6t — | Item | Requirement |
`s0021` [empty/dim] 3t — | --- | --- |
`s0022` [added/green] 4t — | OS | Linux |
`s0023` [protected/amber] 12t prot=version_gate — | Python | 3.10–3.13 (only if not using Docker) |
`s0024` [unscored/plain] 29t — | CPU | 4th Gen Intel Xeon or newer; must expose `amx_tile`, `amx_bf16`, `amx_int8` for best BF16/INT8 performance |
`s0025` [redundant/grey] 70t — | Tools | `curl`, `numactl`, `jq`, `g++`, `python3-dev`, `python3-venv` (`sudo apt-get install -y --no-install-recommends curl git jq numactl htop python3-venv python3-full g++ python3-dev`). `g++` and Python headers are required by PyTorch inductor to JIT-compile CPU kernels. |
`s0026` [redundant/grey] 26t — | Docker | Recent Docker with `--cap-add SYS_NICE` and `--security-opt seccomp=unconfined` permitted |
`s0027` [empty/dim] 8t — ## Procedure 1 — Validate Hardware
`s0028` [protected/amber] 20t prot=ordering — Goal: confirm Xeon generation, AMX support, and NUMA topology before deploying.
`s0029` [unscored/plain] 14t — 1. Inspect CPU model, sockets, cores, threads, NUMA nodes:
`s0030` [unscored/plain] 19t — ```bash ⏎    lscpu | grep -E "Model name|Socket|Core|Thread|NUMA node" ⏎    ```
`s0031` [redundant/grey] 9t — 2. Check for AMX and AVX-512 flags:
`s0032` [redundant/grey] 20t — ```bash ⏎    lscpu | grep -E "amx_(tile|bf16|int8)|avx512_bf16|avx512f|avx2" ⏎    ```
`s0033` [unscored/plain] 24t — - **All of `amx_tile`, `amx_bf16`, `amx_int8` present** → proceed; BF16 AMX kernels will activate.
`s0034` [redundant/grey] 40t — - **AMX missing** --> Warn user. vLLM will still run, but inference throughput will be substantially lower. Recommend a 4th Gen Xeon (Sapphire Rapids) or newer.
`s0035` [unscored/plain] 6t — 3. Inspect NUMA topology:
`s0036` [unscored/plain] 9t — ```bash ⏎    numactl --hardware ⏎    ```
`s0037` [unscored/plain] 22t — Record the NUMA node count `N` — it drives `--tensor-parallel-size` and KV cache sizing.
`s0038` [empty/dim] 10t — ## Procedure 2 — Deploy (Docker Fast Path)
`s0039` [redundant/grey] 23t — Goal: serve a model via the official `vllm/vllm-openai-cpu` image with Xeon-tuned env vars.
`s0040` [protected/amber] 15t prot=version_gate — 0. (Optional) Install Docker if not present (Ubuntu 24.04):
`s0041` [unscored/plain] 49t — ```bash ⏎    sudo apt-get update ⏎    sudo apt-get install -y docker.io ⏎    sudo systemctl enable --now docker ⏎    sudo usermod -aG docker $USER ⏎    newgrp docker   # apply group without re-login ⏎    ```
`s0042` [protected/amber] 16t prot=negation — 1. Pin a release tag (do not use `latest-x86_64` in production):
`s0043` [protected/amber] 42t prot=version_gate — ```bash ⏎    export VLLM_VERSION=0.20.2   # update to the latest release that meets the minimum above ⏎    docker pull vllm/vllm-openai-cpu:v${VLLM_VERSION}-x86_64 ⏎    ```
`s0044` [empty/dim] 19t — 2. Run the container with the required Xeon env vars and Docker capabilities:
`s0045` [unscored/plain] 118t — ```bash ⏎    docker run --rm \ ⏎      --name vllm-cpu \ ⏎      --security-opt seccomp=unconfined \ ⏎      --cap-add SYS_NICE \ ⏎      --shm-size=8g \ ⏎      -p 8000:8000 \ ⏎      -e HF_TOKEN="${HF_TOKEN}" \ ⏎      -e VLLM_CPU_KVCACHE_SPACE=20 \ ⏎      -e VLLM_CPU_OMP_THREADS_BIND=auto \ ⏎      -e VLLM_CPU_NUM_OF_RESERVED_CPU=1 \ ⏎      vllm/vllm-openai-cpu:v${VLLM_VERSION}-x86_64 \ ⏎      <model-id> \ ⏎      --dtype=bfloat16 \ ⏎      --max-num-batched-tokens 2048 \ ⏎      --max-num-seqs 128 ⏎    ```
`s0046` [redundant/grey] 49t — - `SYS_NICE` + `seccomp=unconfined` enable vLLM's NUMA memory-policy calls. Without them serving still works but logs may show `get_mempolicy: Operation not permitted` and NUMA placement weakens.
`s0047` [unscored/plain] 26t — - `VLLM_CPU_KVCACHE_SPACE` is in GiB **per NUMA node** (start `20`–`40`) — must fit in node-local memory.
`s0048` [unscored/plain] 31t — - `VLLM_CPU_OMP_THREADS_BIND=auto` binds OpenMP workers to NUMA-local cores. For manual control use ranges like `0-31|32-63`.
`s0049` [redundant/grey] 27t — - `VLLM_CPU_NUM_OF_RESERVED_CPU=1` keeps a core free for API serving, tokenization, networking, and OS work.
`s0050` [empty/dim] 11t — 3. Validate the OpenAI-compatible endpoint:
`s0051` [unscored/plain] 68t — ```bash ⏎    curl http://localhost:8000/v1/chat/completions \ ⏎      -H "Content-Type: application/json" \ ⏎      -d '{ ⏎        "model": "<model-id>", ⏎        "messages": [{"role": "user", "content": "Give three CPU inference tuning tips."}], ⏎        "max_tokens": 128 ⏎      }' ⏎    ```
`s0052` [empty/dim] 10t — ## Procedure 3 — Tune Performance Knobs
`s0053` [empty/dim] 13t — Goal: improve TTFT / TPOT / throughput methodically.
`s0054` [redundant/grey] 10t — **Change one knob per run** and compare.
`s0055` [unscored/plain] 5t — 1. Pick the use case:
`s0056` [unscored/plain] 21t — - **Online serving** → start `--max-num-batched-tokens 2048`, `--max-num-seqs 128`.
`s0057` [unscored/plain] 20t — - **Offline batch** → start `--max-num-batched-tokens 4096`, `--max-num-seqs 256`.
`s0058` [redundant/grey] 8t — 2. Set `--tensor-parallel-size`:
`s0059` [redundant/grey] 9t — - Single NUMA node → leave default.
`s0060` [unscored/plain] 16t — - Multi NUMA → set to the NUMA node count `N` from Procedure 1.
`s0061` [added/green] 19t prot=negation — - **`--tensor-parallel-size=6` is currently unsupported on CPU; avoid it.**
`s0062` [unscored/plain] 13t — 3. Size `VLLM_CPU_KVCACHE_SPACE` (GiB per NUMA node):
`s0063` [unscored/plain] 26t — - Start at `20`–`40`. Larger value → more concurrency / longer context, but must fit in node-local RAM.
`s0064` [redundant/grey] 12t — - If the server OOMs or pages, halve and retry.
`s0065` [unscored/plain] 14t — 4. Bind OpenMP threads with `VLLM_CPU_OMP_THREADS_BIND`:
`s0066` [redundant/grey] 38t — - Prefer `auto`. Use manual ranges (`0-31|32-63`) only when `auto` mis-pins (verify with `numastat -p $(pgrep -f 'vllm serve|api_server' | head -n1)`).
`s0067` [unscored/plain] 12t — 5. (Experimental) Low-latency small-batch serving:
`s0068` [unscored/plain] 27t — - `VLLM_CPU_SGL_KERNEL=1` enables x86 small-batch kernels. Requires AMX, BF16 weights, and compatible shapes.
`s0069` [unscored/plain] 14t — 6. Quantization (when functional quality is acceptable):
`s0070` [protected/amber] 27t prot=ordering — - Try INT8 or AWQ to reduce weight memory and memory-bandwidth pressure. Validate quality before promoting.
`s0071` [empty/dim] 17t — Full knob reference: [tuning matrix](./references/tuning-matrix.md).
`s0072` [empty/dim] 13t — ## Procedure 4 — Benchmark (Minimal CPU Walkthrough)
`s0073` [empty/dim] 24t — Goal: measure TTFT, TPOT, and throughput against the running server with a reproducible warm-up.
`s0074` [redundant/grey] 15t — 1. Confirm the server is reachable and inspect environment:
`s0075` [redundant/grey] 70t — ```bash ⏎    curl -s http://localhost:8000/v1/models | jq . ⏎    docker exec vllm-cpu vllm collect-env   # or `vllm collect-env` for native installs ⏎    SERVER_PID=$(pgrep -f 'vllm serve|api_server' | head -n 1) ⏎    numastat -p "${SERVER_PID}"             # verify NUMA locality ⏎    ```
`s0076` [protected/amber] 22t prot=negation — 2. Run `vllm bench serve` with warm-ups (warm-ups avoid measuring JIT/compile overhead):
`s0077` [redundant/grey] 81t — ```bash ⏎    vllm bench serve \ ⏎      --model <model-id> \ ⏎      --dataset-name random \ ⏎      --random-input-len 128 \ ⏎      --random-output-len 128 \ ⏎      --num-prompts 100 \ ⏎      --num-warmups 5 \ ⏎      --request-rate inf \ ⏎      --save-result \ ⏎      --result-dir ./bench-results \ ⏎      --percentile-metrics ttft,tpot,itl ⏎    ```
`s0078` [unscored/plain] 41t — > **Execution context:** prefix `vllm bench serve` with `docker exec vllm-cpu` if you deployed via Procedure 2 (Docker), or run it directly on a native/venv install.
`s0079` [added/green] 42t prot=negation — A native `Failed to infer device type` error means the generic CUDA wheel is installed instead of the CPU wheel — reinstall the wheel whose version ends in `+cpu` (e.g.
`s0080` [protected/amber] 14t prot=version_gate — `0.20.2+cpu`) from `https://download.pytorch.org/whl/cpu`.
`s0081` [unscored/plain] 12t — 3. Sweep methodically — **one variable per run**:
`s0082` [added/green] 14t — - Vary input/output lengths: `64`, `128`, `256`, `512`.
`s0083` [unscored/plain] 18t — - Vary concurrency via `--num-prompts`: `10`, `50`, `100`, `200`, `500`.
`s0084` [redundant/grey] 24t — - Track TTFT, TPOT, output tokens/sec, requests/sec, peak RSS, NUMA locality, and any OOM events.
`s0085` [unscored/plain] 60t — - When tuning, change only one of `VLLM_CPU_KVCACHE_SPACE`, `VLLM_CPU_OMP_THREADS_BIND`, `--max-num-batched-tokens`, `--max-num-seqs`, or `--block-size` per run. Compare results across runs using the saved JSON files in `./bench-results`.
`s0086` [unscored/plain] 59t — 4. For the full CI-grade harness (`run-performance-benchmarks.sh` with `ON_CPU=1`, `SERVING_JSON`, `DRY_RUN`, `MODEL_FILTER`, `DTYPE_FILTER`), see the upstream [vLLM benchmarking docs](https://docs.vllm.ai/en/latest/benchmarking/cli/).
`s0087` [empty/dim] 8t — ## Output the Agent Should Produce
`s0088` [protected/amber] 13t prot=ordering — After running these procedures, return to the user:
`s0089` [redundant/grey] 22t — - The hardware validation summary (Xeon generation, AMX flags present, NUMA node count).
`s0090` [unscored/plain] 19t — - The exact `docker run` command used, with values chosen for their hardware.
`s0091` [redundant/grey] 27t — - Any tuning recommendations with the **one knob changed** per recommendation and the expected metric impact.
`s0092` [unscored/plain] 20t — - Benchmark numbers (TTFT, TPOT, throughput) with the corresponding configuration.
`s0093` [empty/dim] 3t — ## References
`s0094` [empty/dim] 24t — - [Tuning matrix](./references/tuning-matrix.md) — full env-var / CLI knob table with guard rails.
`s0095` [empty/dim] 24t — - [vLLM CPU installation guide](https://docs.vllm.ai/en/stable/getting_started/installation/cpu/)
`s0096` [empty/dim] 25t — - [vLLM CPU-supported models](https://docs.vllm.ai/en/stable/models/hardware_supported_models/cpu/)
`s0097` [empty/dim] 24t — - [vLLM optimization and tuning guide](https://docs.vllm.ai/en/stable/configuration/optimization/)
`s0098` [empty/dim] 24t — - [vLLM Intel quantization support](https://docs.vllm.ai/en/stable/features/quantization/inc/)
`s0099` [empty/dim] 28t — - [Intel Xeon AI Performance Advisor (cloud)](https://xeonprocessoradvisor.intel.com/csp-ai-performance-advisor)
`s0100` [empty/dim] 30t — - [Intel Xeon AI Performance Advisor (on-prem)](https://xeonprocessoradvisor.intel.com/on-prem-ai-performance-advisor)
`s0101` [empty/dim] 20t — - [Intel AI Software Catalog — Model Guidance](https://swcatalog.intel.com/models)
