# B-004 A miscopied marker is reported as "truncated" (bug, high impact)

**Seen:** oneDAL root AGENTS.md (6 KB) shows T (truncated) in 8 of 23 scenarios; mkl_umath, mkl_fft, mkl_random, dpnp, sklearnex show scattered T on 2-7 KB files. Claude Code does not truncate files that small.
**Evidence:** oneDAL/runs/B1-reach-claude-haiku__20261201T222130Z, scenario cwd=. : expected head RCB3E71A, model answered RC3E71A (one letter dropped). Tail matched, so the cell became T. No "unknown tokens" warning was printed for it.
**Cause:** `reach.py` classifies by exact token match; a model's copy error on the head token is read as "head not present". Haiku makes such errors when several files are loaded at once.
**Impact:** a false "your guidance is truncated" finding is exactly what a maintainer would act on. Every T in this lab is suspect until re-checked.
**Fix:**
1. Match tokens with edit distance <= 1 against the run's own token set (tokens are random, so a near-miss to exactly one expected token is unambiguous); classify as loaded, record `misread: true`.
2. Always list near-miss and unknown tokens in the warning line, including for T cells.
3. Make tokens copy-safe: fixed alphabet without look-alikes, and a check character, so a miscopy is detectable without guessing.
4. Only print T after a repeat confirms it (see F-005).
**Test:** stub harness answering a token with one deleted or swapped character; assert class loaded + misread flag + warning; assert two near-misses equidistant from two expected tokens stay unresolved.

**Lab-wide check (1 Dec):** 21 T cells across 7 repos, 0 real. oneDAL 8 T / 7 one-letter near-misses; mkl_umath 3 / 4; mkl_random 1 / 2; dpnp 2 / 1. mkl_fft's 5 T are a second kind: the model wrote `RC FD1CA3` (a space inside the token) every time. So the fix also needs: strip whitespace and punctuation inside a candidate before matching. sklearnex's 2 T not yet traced.

**Full trace (2 Dec), replaces the counts above:** all 21 T cells read from the raw answers. Every one is a copy error of the missing marker, none a real truncation. Kinds seen: leading characters dropped (`RC94A0` for `RCFB94A0`, `RC1CA3` for `RCFD1CA3`), one letter dropped (`RC3E71A`), letters swapped (`RC3B71A` for `RCB3E71A`), a space inserted (`RC FD1CA3`, `RC BADC8A`), scrambled (`RC9F3C2E` for `RCF3C8E2`). So edit distance 1 is not enough: match on the longest common suffix of >= 4 hex characters when exactly one expected token fits, else flag. Better still, design tokens that survive copying (see fix 3).
