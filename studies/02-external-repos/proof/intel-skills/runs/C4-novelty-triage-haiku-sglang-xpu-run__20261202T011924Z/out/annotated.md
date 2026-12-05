# novelty: sglang-xpu-run × haiku

- **green** — carries knowledge the model did not have without this artifact
- **grey** — redundant: an atom the model already answered without this artifact (this wins over still_missing); or inert: no atom has a measured outcome, and one is judged inert or scaffolding (this wins over an unprobed useful atom)
- **red** — carries a conflicting atom, or one the artifact made the model get wrong
- **amber** — protected: a negation, version gate, ordering constraint or threshold
- **blue** — states something the model got wrong with and without it, and nothing it already knew: rephrase or promote it
- **plain** — carries atoms with no measured outcome and none judged inert or scaffolding (unprobed atoms judged useful, atoms the value judge did not answer for, or atoms outside a capped run's sample), so no colour is claimed
- **hatched** — not read: every extraction call for this span failed, so what it carries is unknown
- **dim** — no extracted atom — an upper bound on dead weight, not proof of it

`s0001` [empty/dim] 4t — # sglang-xpu-run
`s0002` [unscored/plain] 18t — SGLang's XPU backend is functional and ships as an official release image:
`s0003` [protected/amber] 8t prot=version_gate — `lmsysorg/sglang:v0.5.20-xpu`.
`s0004` [protected/amber] 34t prot=ordering — Verify GPU detection before serving; SGLang ⏎ silently falls back to CPU and you'll only notice when throughput is 50× ⏎ lower than expected.
`s0005` [protected/amber] 38t prot=negation — If you don't specifically need RadixAttention prefix caching or ⏎ grammar-constrained output, prefer **vllm-xpu-run** — its Intel coverage ⏎ is broader today.
`s0006` [protected/amber] 15t prot=ordering — ## Step 0 — discover GPUs and host RAM before anything else
`s0007` [protected/amber] 10t prot=ordering — Run **xpu-discover** first, or at minimum:
`s0008` [unscored/plain] 126t — ```sh ⏎ # GPU inventory ⏎ xpu-smi discovery ⏎  ⏎ # Count cards and host RAM — used to size ZE_AFFINITY_MASK and --tp ⏎ GPU_COUNT=$(xpu-smi discovery 2>/dev/null | grep -cE "^\| +[0-9]|Device [0-9]+:") ⏎ [ "${GPU_COUNT:-0}" -gt 0 ] || GPU_COUNT=1 ⏎ RAM_GB=$(awk '/MemTotal/{print int($2/1024/1024)}' /proc/meminfo) ⏎ RENDER_GID=$(getent group render 2>/dev/null | cut -d: -f3) ⏎ RENDER_GID=${RENDER_GID:-$(stat -c '%g' /dev/dri/renderD128 2>/dev/null)} ⏎ echo "GPUs: $GPU_COUNT  RAM: ${RAM_GB} GB  render GID: $RENDER_GID" ⏎ ```
`s0009` [unscored/plain] 27t — Use `GPU_COUNT` to set `ZE_AFFINITY_MASK` and `--tp`; use `RENDER_GID` in ⏎ every `docker run` command below.
`s0010` [empty/dim] 6t — ## CUDA → XPU cheat sheet
`s0011` [empty/dim] 4t — | CUDA | Intel |
`s0012` [empty/dim] 2t — |---|---|
`s0013` [added/green] 15t prot=version_gate — | `lmsysorg/sglang:latest` | `lmsysorg/sglang:v0.5.20-xpu` |
`s0014` [unscored/plain] 25t — | `--gpus all` | `--device /dev/dri -v /dev/dri/by-path:/dev/dri/by-path --group-add <render-gid>` |
`s0015` [unscored/plain] 20t — | `--device cuda` (implicit) | `--device xpu` + `--attention-backend intel_xpu` |
`s0016` [unscored/plain] 12t — | `--tp 2` | `--tp 2` + `ZE_AFFINITY_MASK=0,1` |
`s0017` [protected/amber] 18t prot=ordering — | `--quantization awq` | **validate content before trusting it on XPU** |
`s0018` [unscored/plain] 17t — | `--quantization fp8` | works (runtime BF16→FP8 weight conversion) |
`s0019` [unscored/plain] 16t — | conda env + `setvars.sh` | nothing to activate — see below |
`s0020` [empty/dim] 4t — ## Pull the image
`s0021` [protected/amber] 66t prot=version_gate,threshold — ```sh ⏎ # Skip the pull when the image is already local — it is ~36 GB unpacked, and ⏎ # a slow or proxied registry otherwise eats the whole session in diagnostics. ⏎ IMG=lmsysorg/sglang:v0.5.20-xpu ⏎ docker image inspect "$IMG" >/dev/null 2>&1 || docker pull "$IMG" ⏎ ```
`s0022` [protected/amber] 17t prot=version_gate — Use `lmsysorg/sglang:v0.5.20-xpu` in all `docker run` commands below.
`s0023` [empty/dim] 4t — Which tag to use:
`s0024` [unscored/plain] 65t — - `lmsysorg/sglang:v<version>-xpu` — **prefer this.** Official per-release ⏎   XPU image, built by the sgl-project release workflow from ⏎   `docker/xpu.Dockerfile` at the matching tag. Pinned, reproducible. ⏎   Substitute a newer `v<version>-xpu` tag when one ships.
`s0025` [protected/amber] 18t prot=negation — What the image already contains, so you don't wrap the launch command:
`s0026` [unscored/plain] 40t — - Python lives in a venv at `/opt/venv` that is **already on `PATH`** — ⏎   run `python3 -m sglang.launch_server` directly. There is no conda env ⏎   to activate.
`s0027` [added/green] 27t — - oneAPI env vars are baked into the image config ⏎   (`SETVARS_COMPLETED=1`) — do **not** source `setvars.sh`.
`s0028` [unscored/plain] 27t — - The container runs as **root** with `CMD ["bash"]` and no entrypoint, ⏎   so `--entrypoint` is unnecessary.
`s0029` [protected/amber] 33t prot=version_gate — - Level Zero UMD pinned + `apt-mark hold`-ed: compute-runtime ⏎   `26.18.38308.1`, IGC `2.34.4`, gmmlib `22.10.0`; `torch 2.13.0+xpu`.
`s0030` [empty/dim] 14t — ## Pre-flight: verify XPU is visible inside the container
`s0031` [unscored/plain] 35t — Optional when a launch follows immediately — it costs a container start and ⏎ the verify block reports `DIED` with the same Level Zero error.
`s0032` [added/green] 21t — Run it when ⏎ *diagnosing* (no XPU found, `zeInit` failure, a new host), not as a gate.
`s0033` [protected/amber] 150t prot=version_gate — ```sh ⏎ RENDER_GID=$(getent group render 2>/dev/null | cut -d: -f3) ⏎ RENDER_GID=${RENDER_GID:-$(stat -c '%g' /dev/dri/renderD128 2>/dev/null)} ⏎  ⏎ docker run --rm \ ⏎     --network host --ipc=host --shm-size=16g \ ⏎     --device /dev/dri \ ⏎     -v /dev/dri/by-path:/dev/dri/by-path \ ⏎     --group-add "$RENDER_GID" \ ⏎     -e ZE_AFFINITY_MASK=0 \ ⏎     lmsysorg/sglang:v0.5.20-xpu \ ⏎     python3 -c 'import torch; n = torch.xpu.device_count(); \ ⏎                 print("xpu count:", n); \ ⏎                 print(torch.xpu.get_device_name(0) if n else "NO DEVICE"); \ ⏎                 assert n > 0, "NO XPU VISIBLE"' ⏎ ```
`s0034` [unscored/plain] 10t — If `xpu count: 0` see Common errors below.
`s0035` [empty/dim] 6t — ## Why each container flag
`s0036` [unscored/plain] 62t — - `--device /dev/dri` + `-v /dev/dri/by-path:/dev/dri/by-path` — Intel has ⏎   no `--gpus` flag; you pass the DRM nodes directly, and Level Zero ⏎   discovers devices through the `/by-path` symlinks. Without the bind ⏎   mount some images report no XPU.
`s0037` [redundant/grey] 84t — - `--group-add "$RENDER_GID"` — `/dev/dri/renderD*` is mode 660 owned by ⏎   the `render` group. This image runs as root, which bypasses the group ⏎   check, so the flag is not strictly required here — keep it anyway: it is ⏎   what makes the same command work if you add `--user`, and upstream CI ⏎   adds both the `video` and `render` GIDs.
`s0038` [unscored/plain] 64t — - **`--privileged` is not required.** Earlier non-root sglang images ⏎   needed it on Battlemage; the pinned-UMD release image does not (verified ⏎   on Arc Pro B70). Only reach for it if `zeInit` fails with a permission ⏎   error that `--group-add` doesn't fix.
`s0039` [unscored/plain] 53t — - `--network host` — simplifies port handling (sglang uses 30000 + ⏎   internal RPC ports). Swapping it for `-p 30000:30000` also sidesteps the ⏎   multi-GPU interface trap below (bridge mode was verified unaffected).
`s0040` [redundant/grey] 35t — - `--shm-size=16g` (or `--ipc=host`) — sglang's scheduler uses shared ⏎   memory more aggressively than vLLM. Default Docker shm is too small.
`s0041` [unscored/plain] 42t — - `-v "$HOME/.cache/huggingface:/root/.cache/huggingface"` — reuse the ⏎   host Hub cache. The container is root, so `/root/.cache/huggingface` ⏎   is the path sglang reads.
`s0042` [empty/dim] 10t — ## Quickstart — serve one text-gen model
`s0043` [unscored/plain] 51t — **Skip this step unless you need it.** The container downloads weights ⏎ itself into the mounted cache, and `hf` is often absent on the host — do ⏎ not install it or hunt for an alternative CLI, just launch.
`s0044` [unscored/plain] 20t — Pre-download ⏎ only if you want the download outside the server's startup window:
`s0045` [unscored/plain] 50t — ```sh ⏎ # Only if `command -v hf` succeeds; unset ALL_PROXY if it is a SOCKS URL ⏎ # (hf CLI doesn't support SOCKS). Gated models need HF_TOKEN. ⏎ unset ALL_PROXY all_proxy ⏎ hf download Qwen/Qwen3-0.6B ⏎ ```
`s0046` [empty/dim] 12t — Launch (single GPU — for multi-GPU see below):
`s0047` [protected/amber] 314t prot=negation,version_gate — ```sh ⏎ RENDER_GID=$(getent group render 2>/dev/null | cut -d: -f3) ⏎ RENDER_GID=${RENDER_GID:-$(stat -c '%g' /dev/dri/renderD128 2>/dev/null)} ⏎  ⏎ # Keep the container name literal (no shell variable): docker logs/stop and ⏎ # cleanup tooling identify the container by the name in this command. ⏎ # If the name is taken, stop here — never force-remove it (Common errors). ⏎ docker ps -a --format '{{.Names}}' | grep -qx sglang-xpu && { ⏎     echo "sglang-xpu exists — reuse it, stop it if it is yours, or pick another literal name"; exit 1; } ⏎  ⏎ # No --rm: a container that dies during init takes its log with it, and that ⏎ # log is the whole diagnosis. It is removed explicitly at cleanup instead. ⏎ docker run -d --name sglang-xpu \ ⏎     --network host --ipc=host --shm-size=16g \ ⏎     --device /dev/dri \ ⏎     -v /dev/dri/by-path:/dev/dri/by-path \ ⏎     -v "$HOME/.cache/huggingface:/root/.cache/huggingface" \ ⏎     -e HF_TOKEN \ ⏎     --group-add "$RENDER_GID" \ ⏎     -e ZE_AFFINITY_MASK=0 \ ⏎     lmsysorg/sglang:v0.5.20-xpu \ ⏎     python3 -m sglang.launch_server \ ⏎         --model Qwen/Qwen3-0.6B \ ⏎         --device xpu \ ⏎         --tp 1 \ ⏎         --attention-backend intel_xpu \ ⏎         --disable-overlap-schedule \ ⏎         --page-size 64 \ ⏎         --host 0.0.0.0 --port 30000 ⏎ ```
`s0048` [empty/dim] 14t — ## Verify: readiness + warmup + smoke test, in one command
`s0049` [protected/amber] 30t prot=ordering — <a id="verify-block"></a>Run this **exactly once** after any launch, editing ⏎ only the three variables on the first line.
`s0050` [protected/amber] 39t prot=negation — It is one block on purpose: ⏎ readiness, warmup, and the content-validated smoke test are a single ⏎ round trip, so a slow start can't consume the whole session.
`s0051` [protected/amber] 74t prot=threshold — **Run it in the foreground.** It self-terminates (~30 s on a healthy ⏎ server, and it is bounded on every path), so backgrounding buys nothing ⏎ and moves the completion text out of your transcript — leaving you, and ⏎ anyone reading the run afterwards, with no evidence the server actually ⏎ answered.
`s0052` [unscored/plain] 11t — The printed `content:` line *is* the proof.
`s0053` [added/green] 514t prot=negation,version_gate,ordering,threshold — ```sh ⏎ NAME=sglang-xpu; PORT=30000; MODEL=Qwen/Qwen3-0.6B ⏎  ⏎ # 1. Readiness: poll the HTTP endpoint. Exits on ready, on container death, ⏎ #    or at the 120 s deadline; each probe is capped at 5 s so a stalled ⏎ #    endpoint can't hold the loop. Never loop on `docker logs`: the log is ⏎ #    for the post-mortem, not the readiness signal. ⏎ T0=$(date +%s) ⏎ while [ $(( $(date +%s) - T0 )) -lt 120 ]; do ⏎     curl -sf --connect-timeout 2 --max-time 5 "http://127.0.0.1:$PORT/v1/models" >/dev/null \ ⏎         && { echo "READY after $(( $(date +%s) - T0 ))s"; break; } ⏎     docker ps --format '{{.Names}}' | grep -qx "$NAME" || { echo "DIED — run: docker logs --tail 50 $NAME"; break; } ⏎     sleep 2 ⏎ done ⏎ curl -sf --connect-timeout 2 --max-time 5 "http://127.0.0.1:$PORT/v1/models" >/dev/null || { ⏎     echo "NOT READY — run: docker logs --tail 50 $NAME"; exit 1; } ⏎  ⏎ # 2. Warmup: the first request absorbs kernel compilation (10–60x slower). ⏎ # --max-time: a TP hang (see Multi-GPU) never returns; fail fast instead. ⏎ curl -s --max-time 120 "http://127.0.0.1:$PORT/v1/chat/completions" \ ⏎     -H 'Content-Type: application/json' \ ⏎     -d "{\"model\":\"$MODEL\",\"messages\":[{\"role\":\"user\",\"content\":\"warmup\"}],\"max_tokens\":8}" \ ⏎     >/dev/null || { echo "WARMUP TIMED OUT — server accepted the request but never answered"; exit 1; } ⏎  ⏎ # 3. Smoke test: validate CONTENT, not just HTTP 200. ⏎ curl -s --max-time 120 "http://127.0.0.1:$PORT/v1/chat/completions" \ ⏎     -H 'Content-Type: application/json' \ ⏎     -d "{\"model\":\"$MODEL\",\"messages\":[{\"role\":\"user\",\"content\":\"Say hi in one sentence.\"}],\"max_tokens\":64}" \ ⏎   | python3 -c " ⏎ import sys, json ⏎ m = json.load(sys.stdin)['choices'][0]['message'] ⏎ content = (m.get('reasoning_content') or '') + (m.get('content') or '') ⏎ print('content:', content[:120]) ⏎ assert len(content) > 10 and not set(content).issubset(set('! ')), \ ⏎     'looks like garbage — check quant and XPU placement' ⏎ assert '<|channel|>' not in content, 'raw gpt-oss tokens — add --reasoning-parser gpt-oss' ⏎ print('SMOKE TEST PASS') ⏎ " ⏎ ```
`s0054` [added/green] 38t prot=threshold — Measured on Arc Pro B70 with a warm HF cache, Qwen3-0.6B: ready in ~28 s ⏎ at `--tp 1` and ~32 s at `--tp 2`, so the 120 s cap is ample for a small ⏎ model.
`s0055` [unscored/plain] 11t — Raise it for large weights or a cold cache.
`s0056` [unscored/plain] 16t — `/v1/models` also tells ⏎ you the exact `id` to send as `"model"`.
`s0057` [unscored/plain] 40t — `MODEL` must match the `id` in `/v1/models` exactly — that is the value ⏎ you passed to `--model` (a Hub id here, a container path if you mounted ⏎ weights yourself).
`s0058` [empty/dim] 2t — Cleanup:
`s0059` [protected/amber] 34t prot=version_gate,ordering — `docker stop sglang-xpu && docker rm sglang-xpu` — if it died, read ⏎ `docker logs sglang-xpu` first, since `rm` discards the log for good.
`s0060` [unscored/plain] 12t — ## Multi-GPU (TP) — always pass `FI_TCP_IFACE=lo`
`s0061` [unscored/plain] 14t — **For `--tp > 1` on one host, add `-e FI_TCP_IFACE=lo`.
`s0062` [added/green] 72t prot=negation,ordering — Unconditionally.** ⏎ Ranks all-reduce via torch-XPU → oneCCL → libfabric, which (no usable `shm` ⏎ provider) falls back to TCP and may bind an interface the ranks never reach ⏎ — a Docker bridge under `--network host` here — leaving the server *ready* ⏎ while the **first request never returns**.
`s0063` [unscored/plain] 47t — Loopback is always correct for ⏎ ranks on one machine, costs nothing (measured slightly faster than pinning a ⏎ real NIC), and is inert on single GPU and on images whose `shm` provider ⏎ works.
`s0064` [unscored/plain] 4t — The one exception:
`s0065` [protected/amber] 20t prot=negation — **with `--nnodes > 1` do not use `lo`** — ranks on other ⏎ hosts become unreachable.
`s0066` [unscored/plain] 9t — Pin the NIC the nodes share instead.
`s0067` [protected/amber] 47t prot=threshold — If a TP launch still hangs with the variable set, isolate the collective ⏎ from the server in ~20 s with `scripts/tp_collective_probe.py` (usage and ⏎ verdicts in `references/multi-gpu-tp.md`).
`s0068` [unscored/plain] 27t — If the probe passes, retry at a ⏎ lower `--tp` — upstream reports engine-side hangs on some Arc/B-series hosts.
`s0069` [protected/amber] 17t prot=ordering — First discover available XPUs and validate the requested TP degree:
`s0070` [protected/amber] 149t prot=negation,ordering — ```sh ⏎ GPU_COUNT=$(xpu-smi discovery 2>/dev/null | grep -cE "^\| +[0-9]|Device [0-9]+:") ⏎ [ "${GPU_COUNT:-0}" -gt 0 ] || GPU_COUNT=1 ⏎  ⏎ # Set desired TP — must not exceed available XPUs ⏎ TP=${TP:-$GPU_COUNT} ⏎ if [ "$TP" -gt "$GPU_COUNT" ]; then ⏎     echo "ERROR: requested TP=$TP but only $GPU_COUNT XPU(s) available" >&2 ⏎     exit 1 ⏎ fi ⏎  ⏎ MASK=$(python3 -c "print(','.join(str(i) for i in range($TP)))") ⏎ RENDER_GID=$(getent group render 2>/dev/null | cut -d: -f3) ⏎ RENDER_GID=${RENDER_GID:-$(stat -c '%g' /dev/dri/renderD128 2>/dev/null)} ⏎ echo "Launching TP=$TP on XPUs: $MASK (of $GPU_COUNT available)" ⏎ ```
`s0071` [empty/dim] 2t — Launch:
`s0072` [protected/amber] 186t prot=version_gate — ```sh ⏎ docker ps -a --format '{{.Names}}' | grep -qx sglang-xpu-tp && { ⏎     echo "sglang-xpu-tp exists — reuse it, stop it if yours, or pick another literal name"; exit 1; } ⏎  ⏎ docker run -d --name sglang-xpu-tp \ ⏎     --network host --ipc=host --shm-size=16g \ ⏎     --device /dev/dri \ ⏎     -v /dev/dri/by-path:/dev/dri/by-path \ ⏎     -v "$HOME/.cache/huggingface:/root/.cache/huggingface" \ ⏎     --group-add "$RENDER_GID" \ ⏎     -e ZE_AFFINITY_MASK="$MASK" \ ⏎     -e FI_TCP_IFACE=lo \ ⏎     lmsysorg/sglang:v0.5.20-xpu \ ⏎     python3 -m sglang.launch_server \ ⏎         --model "<model>" \ ⏎         --device xpu --tp "$TP" \ ⏎         --attention-backend intel_xpu \ ⏎         --disable-overlap-schedule --page-size 64 \ ⏎         --host 0.0.0.0 --port 30000 ⏎ ```
`s0073` [protected/amber] 40t prot=negation — **TP is not done until you have validated output.** Run the verify block ⏎ now, with `NAME=sglang-xpu-tp` — copy it as-is, do not substitute a ⏎ `docker logs` wait:
`s0074` [added/green] 432t prot=negation,version_gate,ordering — ```sh ⏎ # MODEL must be quoted until you substitute it — bare <model> is a redirect. ⏎ NAME=sglang-xpu-tp; PORT=30000; MODEL="<model>" ⏎  ⏎ T0=$(date +%s) ⏎ while [ $(( $(date +%s) - T0 )) -lt 120 ]; do ⏎     curl -sf --connect-timeout 2 --max-time 5 "http://127.0.0.1:$PORT/v1/models" >/dev/null \ ⏎         && { echo "READY after $(( $(date +%s) - T0 ))s"; break; } ⏎     docker ps --format '{{.Names}}' | grep -qx "$NAME" || { echo "DIED — run: docker logs --tail 50 $NAME"; break; } ⏎     sleep 2 ⏎ done ⏎ curl -sf --connect-timeout 2 --max-time 5 "http://127.0.0.1:$PORT/v1/models" >/dev/null || { ⏎     echo "NOT READY — run: docker logs --tail 50 $NAME"; exit 1; } ⏎  ⏎ # --max-time: a TP hang (see Multi-GPU) never returns; fail fast instead. ⏎ curl -s --max-time 120 "http://127.0.0.1:$PORT/v1/chat/completions" \ ⏎     -H 'Content-Type: application/json' \ ⏎     -d "{\"model\":\"$MODEL\",\"messages\":[{\"role\":\"user\",\"content\":\"warmup\"}],\"max_tokens\":8}" \ ⏎     >/dev/null || { echo "WARMUP TIMED OUT — server accepted the request but never answered"; exit 1; } ⏎  ⏎ curl -s --max-time 120 "http://127.0.0.1:$PORT/v1/chat/completions" \ ⏎     -H 'Content-Type: application/json' \ ⏎     -d "{\"model\":\"$MODEL\",\"messages\":[{\"role\":\"user\",\"content\":\"Say hi in one sentence.\"}],\"max_tokens\":64}" \ ⏎   | python3 -c " ⏎ import sys, json ⏎ m = json.load(sys.stdin)['choices'][0]['message'] ⏎ content = (m.get('reasoning_content') or '') + (m.get('content') or '') ⏎ print('content:', content[:120]) ⏎ assert len(content) > 10 and not set(content).issubset(set('! ')), \ ⏎     'looks like garbage — check tp/mask and XPU placement' ⏎ assert '<|channel|>' not in content, 'raw gpt-oss tokens — add --reasoning-parser gpt-oss' ⏎ print('SMOKE TEST PASS') ⏎ " ⏎ ```
`s0075` [unscored/plain] 43t — An unsmoke-tested TP server proves nothing: readiness is what the ⏎ all-reduce hang also looks like, and a `--tp`/`ZE_AFFINITY_MASK` mismatch ⏎ can serve HTTP 200 with garbage.
`s0076` [protected/amber] 42t prot=ordering — If the smoke request hits its ⏎ `--max-time`, confirm `FI_TCP_IFACE=lo` reached the container ⏎ (`docker inspect -f '{{.Config.Env}}' sglang-xpu-tp`), then run the probe.
`s0077` [protected/amber] 28t prot=ordering,threshold — Expect ~6 s for the first request and well under 1 s warm; ⏎ both cards should show comparable memory in `xpu-smi`.
`s0078` [unscored/plain] 2t — Cleanup:
`s0079` [unscored/plain] 14t — `docker stop sglang-xpu-tp && docker rm sglang-xpu-tp`.
`s0080` [empty/dim] 6t — ## SGLang flag rationales
`s0081` [redundant/grey] 22t — - `--device xpu` — explicit. SGLang doesn't auto-detect XPU as cleanly ⏎   as vLLM does.
`s0082` [unscored/plain] 66t — - `--attention-backend intel_xpu` — verified-good SYCL kernel path, and ⏎   **not the default**: with no flag, XPU resolves to `triton`, which is ⏎   slower and has patchier coverage. The engine falls back to `triton` ⏎   anyway on a device without XMX (pre-Xe2 hardware).
`s0083` [protected/amber] 49t prot=version_gate — - `--disable-overlap-schedule` — conservative, as in upstream's XPU tests; ⏎   not a known-bug fix (no stalls seen with overlap on: v0.5.20, 96 ⏎   concurrent requests), so dropping it is a fair A/B.
`s0084` [unscored/plain] 42t — - `--page-size 64` — with `intel_xpu`, only `64` and `128` are accepted ⏎   (plus `16`/`32` on the MLA path); anything else is silently rewritten ⏎   to `128` with a warning.
`s0085` [unscored/plain] 15t — - `--tp N` — `ZE_AFFINITY_MASK` must expose exactly N XPUs.
`s0086` [protected/amber] 115t prot=negation,ordering — - `--trust-remote-code` — **security opt-in, not in the launch lines above.** ⏎   Permits arbitrary Python from the model repo to run in the engine. Add it ⏎   only when the model declares repo-local code *and* you trust the publisher. ⏎   Check before assuming you need it, per model: the flag is required only if ⏎   that model's own `config.json` contains an `auto_map` entry. Most mainstream ⏎   models do not. Decide from the config, not from a remembered example.
`s0087` [unscored/plain] 64t — - `--disable-radix-cache` — disables RadixAttention prefix caching. ⏎   Useful for A/B comparisons against vLLM or to isolate decode ⏎   throughput without prefix-cache effects. Omit to keep caching on ⏎   (the default and the main reason to use SGLang over vLLM).
`s0088` [empty/dim] 12t — ## Quantization: what works, what silently fails
`s0089` [empty/dim] 4t — | Quant | Status |
`s0090` [empty/dim] 2t — |---|---|
`s0091` [redundant/grey] 27t — | `fp8` | **works** — runtime BF16→FP8, ~half BF16 size, KV stays BF16 unless `--kv-cache-dtype fp8_e4m3` |
`s0092` [unscored/plain] 72t — | `mxfp4` MoE | native MXFP4 checkpoints (e.g. `openai/gpt-oss-20b`) run via `sgl-kernel-xpu` W4A16; auto-registered on `--device xpu`, no extra flag. Xe2 / BMG only. For gpt-oss add `--reasoning-parser gpt-oss`, or its reasoning channel lands in `content` as raw `<\|channel\|>…` tokens |
`s0093` [protected/amber] 23t prot=ordering — | `awq` | has produced HTTP 200 with non-language content on XPU — validate before trusting |
`s0094` [unscored/plain] 32t — | `gptq`, `marlin`, `awq_marlin`, `bitsandbytes`, `mxfp8`, `compressed-tensors`, `modelopt_*` | unverified — validate content |
`s0095` [unscored/plain] 20t — | AutoRound | auto-detected via `quantization_config.quant_method=auto-round` |
`s0096` [protected/amber] 22t prot=negation — Never accept HTTP 200 alone — confirm `content` (and `reasoning_content`) is language.
`s0097` [protected/amber] 10t prot=version_gate — ## Also in this image (opt-in, v0.5.20)
`s0098` [redundant/grey] 44t — - **XPU graph capture** — off by default: `--cuda-graph-backend-decode full`, ⏎   `--cuda-graph-backend-prefill tc_piecewise|breakable`. Less launch ⏎   overhead, slower startup.
`s0099` [protected/amber] 97t prot=ordering — - **Memory saver** — `--enable-memory-saver`, then ⏎   `POST /release_memory_occupation` / `/resume_memory_occupation` to hand the ⏎   device back without restarting (`torch_memory_saver` is prebuilt). **A full ⏎   release drops the weights** (resume serves `!!!!…`) — add `--enable-weights-cpu-backup`, ⏎   release only `{"tags":["kv_cache"]}`, or `POST /update_weights_from_disk` after resume.
`s0100` [unscored/plain] 28t — - **P/D disaggregation** — NIXL backend; needs `pip install nixl ⏎   sglang-router` + `UCX_POSIX_USE_PROC_LINK=n`.
`s0101` [protected/amber] 52t prot=ordering — - **MLA / DeepSeek** — kernels and code path ship in the image but no ⏎   SGLang Cookbook XPU model uses MLA and this pack has not served one; ⏎   see `references/spec-decode-and-multimodal.md` before promising it.
`s0102` [unscored/plain] 22t — Details and current limitations: <https://docs.sglang.io/docs/hardware-platforms/xpu>.
`s0103` [empty/dim] 9t — ## Speculative decoding, multimodal
`s0104` [added/green] 35t — See `references/spec-decode-and-multimodal.md` for EAGLE / EAGLE3 flags (NEXTN / ⏎ MTP crashes on this image) and verified multimodal models.
`s0105` [empty/dim] 6t — ## Not on this stack today
`s0106` [unscored/plain] 11t — Route to **vllm-xpu-run** if you need any of:
`s0107` [unscored/plain] 4t — - LoRA hot-swap.
`s0108` [unscored/plain] 13t — - Two-batch overlap (`--enable-two-batch-overlap`).
`s0109` [unscored/plain] 11t — - Expert parallelism on the MXFP4 MoE path.
`s0110` [empty/dim] 4t — ## Common errors
`s0111` [protected/amber] 47t prot=version_gate — - `xpu count: 0` — **UMD/kernel mismatch.** The image pins ⏎   compute-runtime `26.18.38308.1`; if the host `xe` KMD is older than ⏎   that UMD supports, `zeInit` fails. Compare image vs host:
`s0112` [added/green] 60t prot=version_gate — ```sh ⏎   # Note ^(ii|hi): the image apt-mark-holds these, so dpkg shows "hi", not "ii" ⏎   docker run --rm lmsysorg/sglang:v0.5.20-xpu \ ⏎       dpkg -l libze-intel-gpu1 | grep -E "^(ii|hi)" ⏎   dpkg -l libze-intel-gpu1 | grep -E "^(ii|hi)" ⏎   ```
`s0113` [unscored/plain] 25t — Fix by upgrading the host stack (**xpu-system-setup**), or serve with ⏎   **vllm-xpu-run** meanwhile.
`s0114` [protected/amber] 155t prot=negation,ordering — - **Benign startup lines that look like failures.** Healthy startup prints ⏎   `Ignore import error when loading sglang.srt.models.<arch>: No module ⏎   named 'vllm'` (and similar for `cutlass`) — optional model-family plugins ⏎   being skipped, ~4 lines per start. They are not errors. This is why ⏎   readiness comes from polling `/v1/models`, never from grepping the log: ⏎   an `error`-matching grep fires on a healthy server, and a grep for the ⏎   ready banner costs a `docker logs` read per iteration and gives you no ⏎   signal when the container dies. Read the log only after the verify block ⏎   reports `DIED` or `NOT READY`.
`s0115` [protected/amber] 165t prot=negation,ordering — - `Conflict. The container name "/sglang-xpu" is already in use` → ⏎   **never force-remove it** (`docker rm` with `-f`): on a shared host that ⏎   name may belong to someone else's run, and force-removal destroys their ⏎   work. Inspect it first (`docker ps -a --filter name=sglang-xpu`): reuse it ⏎   if it already serves your model, `docker stop` it if it is yours, else ⏎   relaunch with a different **literal** name (`--name sglang-xpu-2`, not a ⏎   shell variable). Same rule for clearing a name preemptively — don't. ⏎   Your own `Exited` container from a failed run is the common case: read ⏎   `docker logs sglang-xpu`, then free the name with `docker rm` (no `-f`).
`s0116` [unscored/plain] 29t — - `EACCES` on `/dev/dri/renderD*` → you added `--user`; add ⏎   `--group-add "$(getent group render | cut -d: -f3)"`.
`s0117` [unscored/plain] 28t — - `ZE_RESULT_ERROR_UNINITIALIZED` from `zeInit` → same UMD mismatch as ⏎   above, or `/dev/dri/by-path` not mounted.
`s0118` [unscored/plain] 34t — - Segfault inside `libsycl` when a cached kernel is reloaded → set ⏎   `SYCL_CACHE_PERSISTENT=0` (what upstream CI does on this runtime).
`s0119` [protected/amber] 32t prot=ordering — - `triton.compiler.errors.CompilationError` on first request → cold ⏎   Triton cache. Mount `TRITON_CACHE_DIR` to a host volume.
`s0120` [added/green] 34t — - `RuntimeError: NCCL` → sglang prints "NCCL" on the XPU path; actual ⏎   backend is oneCCL. Usually a `--tp` / `ZE_AFFINITY_MASK` mismatch.
`s0121` [protected/amber] 38t prot=negation — - HTTP 200 with garbage (`!!!!!!!!...`) → unsupported quant path (use `fp8` ⏎   or BF16), or a memory-saver resume that dropped the weights (see above).
`s0122` [protected/amber] 45t prot=ordering — - Server hangs at "Compiling kernel" → cold kernel cache on first run. ⏎   Watch `xpu-smi dump -d 0 -m 18 -i 1` — high power = compiling, not ⏎   stuck. Persist the cache for next run.
`s0123` [protected/amber] 38t prot=ordering,threshold — - `429 Too Many Requests` pulling image → Docker Hub rate-limiting ⏎   anonymous pulls. Fix: `docker login` for higher limits, or retry ⏎   after 60 seconds.
`s0124` [empty/dim] 3t — ## Env vars
`s0125` [empty/dim] 6t — | Variable | Purpose |
`s0126` [empty/dim] 2t — |---|---|
`s0127` [unscored/plain] 18t — | `ZE_AFFINITY_MASK` | Which XPU(s) the server sees (`0`, `0,1`, …). |
`s0128` [protected/amber] 71t prot=ordering — | `FI_TCP_IFACE=lo` | **Set for every `--tp > 1` launch on one host.** Pins libfabric (oneCCL's OFI transport) to loopback; without it the TP all-reduce can bind an unreachable interface and the first request hangs forever. Wrong only for `--nnodes > 1` — pin the shared NIC there. |
`s0129` [unscored/plain] 30t — | `ONEAPI_DEVICE_SELECTOR=level_zero:0` | Keep SYCL's device view consistent with the `ZE_AFFINITY_MASK`-filtered set. |
`s0130` [unscored/plain] 40t — | `TRITON_CACHE_DIR`, `TORCHINDUCTOR_CACHE_DIR`, `NEO_CACHE_DIR` + `NEO_CACHE_PERSISTENT=1` | Persist compiled kernels across runs (mount to a host volume). |
`s0131` [protected/amber] 34t prot=negation — | `SYCL_CACHE_PERSISTENT=0` | Disable the SYCL persistent kernel cache; upstream CI keeps it off to avoid a `libsycl` crash on reload. |
`s0132` [unscored/plain] 28t — | `SGLANG_SERVER_LAUNCH_TIMEOUT` | Raise for large MoE loads from a cold Hub cache (upstream CI uses 36000). |
`s0133` [added/green] 46t — | `SYCL_UR_USE_LEVEL_ZERO_V2=0` | Force the L0 v1 adapter. Not needed with this image (device discovery verified without it); keep as a fallback if `zeInit`/enumeration misbehaves. |
`s0134` [unscored/plain] 16t — | `HF_TOKEN` | HF auth when downloading inside the container. |
`s0135` [unscored/plain] 14t — | `SGLANG_LOGGING_LEVEL=DEBUG` | Verbose engine logs. |
`s0136` [unscored/plain] 23t — | `ALL_PROXY` / `all_proxy` | Unset if set to `socks://` — `hf` CLI doesn't support SOCKS. |
`s0137` [empty/dim] 8t — ## What this skill does NOT cover
`s0138` [unscored/plain] 12t — - Pure PyTorch / Transformers → **torch-xpu-run**.
`s0139` [unscored/plain] 8t — - vLLM serving → **vllm-xpu-run**.
`s0140` [unscored/plain] 10t — - Benchmarking → **sglang-xpu-bench**.
`s0141` [empty/dim] 3t — ## References
`s0142` [unscored/plain] 18t — - `references/spec-decode-and-multimodal.md` — spec-decode + multimodal
`s0143` [unscored/plain] 31t — - `references/multi-gpu-tp.md` — the `--tp > 1` all-reduce hang: fix, ⏎   root cause, py-spy recipe, and what does not fix it
`s0144` [added/green] 18t — - SGLang XPU docs: <https://docs.sglang.io/docs/hardware-platforms/xpu>
`s0145` [protected/amber] 30t prot=version_gate — - Official image: `docker pull lmsysorg/sglang:v0.5.20-xpu` ⏎   (<https://hub.docker.com/r/lmsysorg/sglang/tags?name=xpu>)
`s0146` [unscored/plain] 22t — - Image recipe: <https://github.com/sgl-project/sglang/blob/main/docker/xpu.Dockerfile>
`s0147` [unscored/plain] 14t — - Intel AutoRound: <https://github.com/intel/auto-round>
