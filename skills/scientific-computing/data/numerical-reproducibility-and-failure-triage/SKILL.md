---
name: numerical-reproducibility-and-failure-triage
description: "Systematically triage crashed or diverged scientific runs across NaN/explosions, OOM, CUDA/MPI/library mismatches and seed/checkpoint determinism before rerunning."
---

# Numerical Reproducibility and Failure Triage

Diagnose crashed, diverged, or non-reproducible scientific jobs systematically by isolating numerical instability, memory exhaustion, runtime/ABI mismatches, and stochastic non-determinism before launching costly retries.

## Decision Procedure & Commands

1. **Preserve the failed attempt untouched:** Never overwrite logs, exit codes, or partial outputs of a failed run—capture exact exit status, Slurm state (`COMPLETED`/`FAILED`/`OUT_OF_MEMORY`/`TIMEOUT`), stderr tail, and input digests first.
2. **Classify the root failure mode from logs and system telemetry before editing code:**

```bash
# Quick read-only failure-mode triage on a completed/failed job log:
grep -nEi "nan|inf|lincs|shake|blow|oom|out of memory|killed|segfault|illegal instruction|cuda error|nccl|glibcxx|importerror" job.log | head -n 30
# Check Slurm accounting for exact exit code, MaxRSS vs ReqMem, and elapsed time:
sacct -j <JOB_ID> --format=JobID,State,ExitCode,Elapsed,ReqMem,MaxRSS,NodeList -P
# Check CPU instruction set & GPU/CUDA driver alignment on the target node:
lscpu | grep -E "Model name|Flags" | head -n 2
nvidia-smi --query-gpu=name,driver_version,memory.total --format=csv
```

3. **Apply a minimal isolated reproducer before full-scale resubmission:** Reproduce the bug on a tiny input (`10–100` steps or `1` batch) with pinned seeds (`PYTHONHASHSEED`, `np.random.default_rng(seed)`, `torch.manual_seed(seed)`), clean environment variables (`unset PYTHONPATH PYTHONHOME VIRTUAL_ENV; export PYTHONNOUSERSITE=1` when switching conda/module stacks), and explicit precision logging (`FP32`/`BF16`/`FP16`/`mixed`).

## Sanity Ranges & Worked Checks

| Failure Signature | Likely Root Cause | First Diagnostic / Remedy |
| --- | --- | --- |
| `NaN` / `LINCS WARNING` / exploding energy | Bad initial contacts, wrong `dt` (`>2 fs` without HMR), unit mismatch (`Å` vs `nm`) | Re-minimize, inspect max force/clashes, check input units and topology bonds |
| `ExitCode 0:9` / `OUT_OF_MEMORY` / `CUDA OOM` | Host RAM (`MaxRSS > ReqMem`) or GPU VRAM overflow | Lower batch size/chunk reads, check dense vs sparse arrays, request matched RAM/VRAM |
| `SIGILL` (`Illegal instruction`, exit `132`) | Binary compiled with AVX-512 / newer arch running on older CPU (or `sm90` on `sm80`) | Match Slurm CPU/GPU constraint (`cpu_gen_icelake`, `sm80` vs `sm90` build) |
| `ImportError` / `GLIBCXX` / ABI crash | Mixed Conda `PYTHONPATH` + cluster `module load` Python | Clear `PYTHONPATH`/`PYTHONHOME`/`VIRTUAL_ENV` and set `PYTHONNOUSERSITE=1` |
| Non-identical reruns on GPU | Nondeterministic CUDA atomics, different thread counts, or unpinned RNG | Distinguish expected floating-point/chaotic drift from true algorithmic bug |

## Stop / Reject Conditions

- **Reject** blind resubmission of a failed job with identical inputs and resources without first identifying whether failure was numerical (`NaN`), memory (`OOM`), ABI/hardware (`SIGILL`/`CUDA`), or transient I/O.
- **Reject** attributing a `NaN` divergence or energy blow-up to "random hardware noise" without verifying inputs, units, and minimization convergence.
- **Stop** before demanding bitwise identity across different GPU architectures, MPI ranks, or long chaotic MD trajectories—define physically grounded numerical tolerances instead.

## Acceptance Output

Return failed-attempt log/exit-code/accounting summary, root-cause category (`numerical`, `memory`, `abi-hardware`, `env-isolation`, `determinism`), minimal reproducer verification result, exact fix applied, and preserved failed-run reference.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/numerical-reproducibility-and-failure-triage.md)
