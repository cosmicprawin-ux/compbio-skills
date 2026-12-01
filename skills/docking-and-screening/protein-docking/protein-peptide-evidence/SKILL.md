---
name: protein-peptide-evidence
description: "Check receptor and peptide chain roles, native interface contacts, and provenance of published protein-peptide docking quality scores."
---

# Protein–peptide docking evidence

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Identify the native complex and any separate receptor reference. Verify the role and author-to-label mapping of each chain using the mmCIF polymer records. Keep the bound complex and separate receptor as distinct inputs.
2. Define the native contact cutoff and eligible atoms. Count each receptor–peptide residue pair once when at least one eligible interchain atom pair meets the cutoff. Record the model, alternate-location handling, chain IDs, cutoff, and pair table.
3. Cite the source of the ranking table and retain rank and metric definitions. For archived DockQ columns, verify the published arithmetic from iRMSD, LRMSD, and Fnat, then apply the stated thresholds. State whether the metrics came from a published table or were calculated from supplied coordinates.

## Additional decision checks

- For peptide search versus known-site refinement, read [public source metadata](../../../../citations/by-skill/protein-peptide-evidence.md). Declare receptor/peptide roles, construct, termini/modifications, initial relative pose and known-site/restraint information.
- For protein-protein docking beyond peptide refinement, read [public source metadata](../../../../citations/by-skill/protein-peptide-evidence.md). For protein-protein docking identify biological assemblies and partner stoichiometry, conformer/construct identity, missing interfaces and interface evidence.

These checks preserve the original native/evidence scope.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-peptide-evidence.md)
