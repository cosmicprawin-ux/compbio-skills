---
name: openmm-restart
description: "Validate OpenMM checkpoint continuation with explicit system/runtime identity, phase-space and clock checks, short numerical controls and nonduplicated output boundaries."
---

# Validate an OpenMM continuation

Bind the System, integrator configuration, engine/version, Platform/properties and relevant hardware before loading a binary checkpoint. Preserve the original checkpoint and its digest. A saved XML State provides a more portable transfer of public fields, but does not preserve all internal RNG state.

Compare restored positions, velocities, box, step and time separately from recomputed energy. Predeclare field-specific tolerances appropriate to precision/platform and record the actual differences. Binary restoration does not justify a universal bitwise-trajectory claim; chaotic divergence at long times is not by itself proof of a bad restart.

Use a short same-runtime uninterrupted-versus-resumed probe when deterministic comparisons are appropriate. Test that an intentionally altered field fails. Preserve the native checkpoint-load result and exact failure if a compatibility boundary is crossed; do not accept another engine's restart just because its filename is familiar.

Bind output segments to the attempt and step/time interval. A restart probe used only for validation must be marked and omitted from production exports, or kept as a separate labeled branch. After restoring a production boundary, ensure no duplicate frames, gap or stale scalar export is silently concatenated.

Read [comparison contract](../../../../references/guide-e5a83502d7fe3793.md) before using a separately chosen implementation. The site profile contains the actual native test, platform and numerical limits. Successful restoration is not a sampling or scientific-acceptance decision.

Bind the actual checkpoint/system/integrator, runtime/platform and boundary exports. A short same-platform comparison does not establish cross-platform or long-time bitwise equivalence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/openmm-restart.md)
