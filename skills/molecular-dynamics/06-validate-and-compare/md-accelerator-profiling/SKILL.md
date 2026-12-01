---
name: md-accelerator-profiling
description: "Profile molecular dynamics configurations using fixed inputs, completed timed work and separate setup, warmup, allocation and scientific-validity scopes."
---

# Profile completed MD work

Read [profiling contracts and evidence](../../../../references/guide-e1494f5337af00c7.md), then the [public source metadata](../../../../citations/by-skill/md-accelerator-profiling.md) for the actual measured implementation.

Freeze coordinates, topology/System, force field, nonbonded settings, constraints, integrator, timestep, temperature/pressure control, seed, step budget and output cadence. Record actual engine/version, host, CPU resources, accelerator, precision, threading and offload/PME settings. Identical inputs and seed do not guarantee identical platform arithmetic/RNG trajectories.

Verify completed finite native work before interpreting timings. Separate interpreter/import startup, context/JIT initialization, warmup, measured blocks, serialization, process wall time, allocation time and queue time. Synchronize accelerator work inside each measured interval; state which energy/readback/output overhead is included.

Compute ns/day = (steps × dt_ps /1000) ×86400 /wall_seconds and label it extrapolated throughput. Preserve individual blocks plus median/range/settings. Sequential timing blocks are neither biological replicas nor uncertainty for an equilibrium observable.

Keep performance and scientific acceptance separate. Finite energies and short completed integration do not validate force fields, establish equilibration or support production sampling. Use task-specific predeclared numerical/scientific diagnostics for those claims; cross-platform stochastic trajectory differences alone do not establish failure.

Describe measured configurations. If hosts, precision, arithmetic implementation or offload differ, disclose them and avoid attributing the full ratio to hardware. Setup latency, workload duration, availability and accuracy requirements matter. GROMACS tuning recommendations are engine-specific; no GROMACS run was measured here.

Require matched source hashes, scientific recipe, settings, completed work and timing scope before a configuration-specific performance ratio. Validate actual outputs and requested-versus-observed platform separately. A selected comparison/tolerance does not provide a generic MD benchmark or establish physical accuracy.

Matched-recipe native14446-atom OpenMMCPU4-thread versus H100NVLCUDA-mixed three1000-step blocks; different hosts/arithmetic; no pure hardware or general MD accuracy ranking.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/md-accelerator-profiling.md)
