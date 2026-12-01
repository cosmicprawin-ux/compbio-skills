---
name: amber-constant-ph-validation
description: "Validate Amber discrete constant-pH state logs, site and state numbering, populations, and pKa sampling prerequisites."
---

# Validate Amber constant-pH outputs

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Match the engine and constant-pH method to the producing topology, CPIN or equivalent site definitions, state-log format, restart and pH metadata. Treat discrete protonation states and continuous lambda trajectories with their respective analysis rules. Sort replica-exchange output by pH where required.
2. Verify state indices, valid states per site, record coverage and restart overlaps. Read the site-specific proton counts from CPIN. Keep transitions between equally protonated tautomers distinct from proton-count changes. Identify initialization records and document the population denominator.

   For a continuous CpHMD trajectory, use the selected method's lambda and tautomer-coordinate definitions. The Shen tutorial defines endpoint populations from lambda<0.2 and lambda>0.8, with mixed states excluded from the endpoint-fraction denominator and their fraction reported. These are analysis conventions for that implementation. Do not count a continuous mixed-state trajectory with a discrete CPIN-state parser.

3. Compare native cphstats counts and populations with an independent state-log readback for a known illustrative case. Report invalid-state, missing-record and sampling limitations. Preserve records that have zero observed transitions or occupancy at an endpoint.
4. For pKa inference, require suitable pH coverage, equilibration, repeated transitions and uncertainty from an appropriate sampling assessment. A short single-pH archive can establish parser and accounting agreement.

[BioExcel Amber constant-pH example](https://mmb.irbbarcelona.org/biobb/workflows/tutorials/biobb_wf_amber_md_setup_ph), [Continuous method distinctions](https://pmc.ncbi.nlm.nih.gov/articles/PMC9910290/)

## Execution and evidence

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/amber-constant-ph-validation.md)
