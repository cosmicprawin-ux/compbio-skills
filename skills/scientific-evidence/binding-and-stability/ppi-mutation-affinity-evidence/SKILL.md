---
name: ppi-mutation-affinity-evidence
description: "Interpret protein-protein and antibody-interface mutation binding effects with correct backgrounds, thermodynamics and censoring."
---

# Ppi mutation affinity evidence

Choose SKEMPI for mutation binding thermodynamics/kinetics, AB-Bind for antibody/interface mutation evidence, and the integrated affinity benchmark for absolute binding/docking cases. Check overlap: AB-Bind material can occur inside SKEMPI; merging database names does not create replication.

AB-Bind includes parent-complex homology models for some entries. Preserve experimental-structure versus modeled-parent provenance and do not label every accompanying structure experimentally determined.

Resolve the PDB chain, insertion code, residue identity, antibody numbering scheme and mutated chain before pairing WT and mutant. SKEMPI uses the PDB form as the reference in its nominal wild-type column; it may be a biologically mutated background and a row may encode a reverse mutation. Preserve this background explicitly. Multi-site substitutions form one measured perturbation; do not split them into independent single mutants or sum them without an additivity assumption.

For matched equilibrium Kd measured at the same temperature and comparable conditions, define binding ΔΔG = RT ln(Kd_mut/Kd_ref), with R in units matching the output energy and T in kelvin. Positive means weaker binding under this convention. State the convention in the result; do not import a folding/unfolding sign rule. Keep kon, koff, ΔH and ΔS distinct. Non-binding or detection-limit records are censored, not arbitrary finite DDG values. Flag unknown temperature and unmatched pH, construct or assay; a standard temperature used for an illustrative calculation is an assumption, not source metadata.

Group evaluation splits by complex/family and mutation background, and keep reverse mutations, homologous interfaces and repeated studies together. Absolute-affinity benchmark rows do not become mutation-DDG labels merely because a structure is available.

Read [public source metadata](../../../../citations/by-skill/ppi-mutation-affinity-evidence.md) when selecting a source or checking a database-specific assertion. Use the linked bibliographic records to locate the original source and inspect the passages supporting a database-specific assertion. Apply endpoint, condition, pairing and evidence-type checks to the caller's actual records. Report which source passages and checks were available; source association alone does not establish claim verification or live database availability.

## Applying the evidence to the requested task

Return a source-resolved mutation/condition table even when temperature or reference pairing remains unknown; withhold only unsupported thermodynamic conversion. If an illustrative temperature is requested, label its ΔΔG as conditional rather than measured metadata.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/ppi-mutation-affinity-evidence.md)
