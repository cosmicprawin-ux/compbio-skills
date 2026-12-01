---
name: antibody-repertoire-structure-evidence
description: "Select antibody repertoire, structure, therapeutic-coverage and immunogenetic annotation sources without inferring unmeasured antigen affinity."
---

Use SAbDab for antibody structure/numbering context, Thera-SAbDab for therapeutic sequence-to-structure coverage, OAS for immune repertoire sequences and study metadata, and the specific IMGT subdatabase for immunogenetic nomenclature/numbering or curated annotations. The legacy SAbDab address now redirects to SAbDab2; verify the active schema rather than assuming old affinity columns persist.

Preserve heavy/light chain pairing status, variable/full chain scope, species, donor/study, isotype and sequencing/annotation processing. Never fabricate a light partner for an unpaired heavy sequence. Keep Chothia, Kabat and IMGT numbering explicit and map via aligned sequence and insertion codes; numeric positions are not interchangeable. Track exact vs near sequence matches and the region over which identity was measured.

Repertoire presence/frequency is not antigen specificity, binding Kd, developability or clinical response. A therapeutic sequence linked to a near-match structure does not inherit experimental affinity or efficacy for the exact therapeutic. Development status is time-sensitive metadata that requires a dated authoritative check for a current claim. A germline annotation is distinct from somatic mutation and an affinity measurement.

For benchmark assembly, split by donor/study and clonotype/family as appropriate, account for repeated public repertoires and PDB structures, and retain the source IDs used to establish antigen binding independently. Use the separate PPI mutation skill for binding ΔΔG evidence; do not substitute OAS abundance for it.

Read [public source metadata](../../../../citations/by-skill/antibody-repertoire-structure-evidence.md) when selecting a source or checking a database-specific assertion. Its source IDs resolve in the track materials manifest and claim index. Use the shared offline audit example for endpoint, condition, pairing and evidence-type rejection checks; these checks do not establish live database availability.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/antibody-repertoire-structure-evidence.md)
