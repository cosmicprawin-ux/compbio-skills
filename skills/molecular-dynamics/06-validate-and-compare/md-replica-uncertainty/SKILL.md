---
name: md-replica-uncertainty
description: "Review equilibration, correlated frames and independent replica estimates for a specified MD observable."
---

# Estimate uncertainty from trajectory observables

1. Record the observable definition, units, analysis window, sampling interval and replica lineage. Treat restarts that extend a trajectory as part of that replica. Check identical trajectory content and how each replica was initialized.
2. Check time traces and window sensitivity before averaging. Compare uncertainty across block widths or use an appropriate autocorrelation estimate. Report the number of usable blocks and independent runs so the estimate can be audited.
3. Use per-replica summaries for between-replica uncertainty. Describe any disagreement between replicas and regard a short trajectory that only verifies imaging or RMSD as a workflow check.

## Decisions carried into this core

Bind uncertainty to the specific selection, timebase, equilibration decision and retained window. Report block-width sensitivity and between-replica disagreement without turning continuation segments or saved frames into independent runs.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/md-replica-uncertainty.md)
