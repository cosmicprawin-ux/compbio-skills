---
name: allosteric-network-comparison
description: "Use when comparing residue communication networks across molecular states, perturbations or replicas, or assessing parameter and sampling sensitivity."
---

# Compare networks and audit robustness

Establish a common ordered residue/node correspondence and comparable descriptors before subtracting networks. Map changed constructs, missing segments, insertions and atom selections explicitly. Use compatible periodic treatment, alignment, contact/persistence rules and weighting conventions. A renamed node or reordered matrix is not a biological network change.

Separate physical conditions, independently initialized replicas, temporal blocks and continuation segments. Adjacent blocks are useful sensitivity diagnostics but are not independent biological systems or replicas. A first-half/last-half split of one short trajectory must remain a temporal comparison rather than an apo/holo or perturbation contrast.

Compare distributions and uncertainty of observables or edge/centrality summaries across available independent runs. Examine cutoff/persistence, alignment, window length and block sensitivity before interpreting a rank or community. Report disconnected components and changes in graph density; differences in paths or centrality can arise from the filtering rule itself. Do not force a path between disconnected endpoints.

Preserve descriptor sign and the meaning of absent/undefined edges in delta networks. Define whether comparison uses common support, union support or excluded nodes. Normalize only with a justified common convention; graph size and connectedness affect centrality scales. Correct for multiple testing where formal edge tests are used and avoid selecting thresholds after seeing the desired experimental residue.

It qualifies mechanics and demonstrates the need for sensitivity reporting; it supplies no robust biological allostery, converged MI, equilibrium populations or physical rates. Request more appropriate independent data before such claims.

## Evidence and implementation scope

Read [public source metadata](../../../../citations/by-skill/allosteric-network-comparison.md) for the captured methods and limits. Use the separate execution and site profiles for tested commands and runtime; this scientific procedure does not select a cluster environment.

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/allosteric-network-comparison.md)
