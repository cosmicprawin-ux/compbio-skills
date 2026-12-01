---
name: nonequilibrium-work-batch-audit
description: "Audit integrated forward/reverse work batches, repeat identities, units and cycle statistics from an existing alchemical run."
---

# Audit a nonequilibrium work batch and physical cycle

Bind the producing transformation, topology/state map, physical leg, endpoint sampling window, temperature, work units and integration convention before using a work table. Keep preflight and production work separate. Extract the declared derivative from the XVG legend; unrelated energy or pV columns are not automatically the path derivative.

For a Crooks/BAR or Jarzynski inference, establish equilibrium sampling of each protocol’s starting endpoint, a defined switching path and its time-reversed counterpart when using bidirectional work, and dynamics/work accounting compatible with the fluctuation relation. Correlated or inadequately equilibrated starting snapshots do not become independent equilibrium work draws because many switches completed. Match the estimator to the thermodynamic ensemble; an NVT Helmholtz-work identity does not by itself specify NPT work accounting.

Preserve physical forward and reverse work in the archive. Adapt the reverse sign only at an estimator API boundary whose convention is known. Select a separately available BAR implementation and check its sample-count convention. Preserve unequal forward/reverse counts when the selected estimator supports them, including the estimator's count correction. An equal-count illustrative routine does not justify discarding observations.

Combine leg estimates using the declared cycle direction and independent-repeat assumptions. Distinguish repeat uncertainty from within-repeat work counts. Check early/late sensitivity and the producing convergence decision alongside the numerical estimate. Reproducing the estimate does not overturn a failed scientific acceptance condition.

## Checks and output

Apply the signed-work/cycle checks described here to declared system, repeat, direction and snapshot identities. Verify temperature/units, sample counts and leg signs; report arithmetic, overlap and convergence separately. No estimator or automatic convergence verdict is supplied.

## Related methods and tested scope

[free-energy-bar-audit](../free-energy-bar-audit/SKILL.md), [md-replica-uncertainty](../../06-validate-and-compare/md-replica-uncertainty/SKILL.md).

Source materials and tools retain their own rights.

For a separately provided work-table implementation, establish the actual field names, direction/snapshot pairing policy, minimum observations and repeat requirements before calling it. Preserve physical work units, system, replicate, direction and snapshot identity in the audit. Record the output energy units and uncertainty construction. An implementation's minimum counts or repeat-based Welch interval are implementation choices whose scientific assumptions need checking.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/nonequilibrium-work-batch-audit.md)
