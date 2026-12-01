---
name: peptide-assay-structure-evidence
description: "Choose peptide sequence, antimicrobial, immune-epitope and structural evidence with chemical identity and experimental context intact."
---

# Peptide assay structure evidence

Select by endpoint: DRAMP/DBAASP/APD for antimicrobial activity and associated toxicity/stability annotations; PepBDB/Propedia for protein-peptide structural interactions; IEDB for B-cell, T-cell and MHC-related epitope assays. The names peptide binding, antimicrobial activity and immune recognition do not denote one interchangeable label.

Treat peptide identity as sequence plus stereochemistry, termini, cyclization/bonds, modifications, multimer state and conjugation. Retain target species/strain or receptor/HLA allele, cell type, media, inoculum, temperature, exposure time, assay protocol, endpoint units/relation and publication. Compare MIC, IC50, hemolysis and cytotoxicity only within a justified assay grouping. An untested sequence is not a negative; reported inactivity applies to its tested conditions. Do not infer safety or clinical efficacy from an AMP label or trial annotation.

Preserve discovery origin separately from validation: APD6 includes AI-predicted discovery categories that its official FAQ describes as experimentally validated. Do not label all such peptides unvalidated, and do not assume a discovery category proves every requested quantitative endpoint. Propedia26 computed affinity/Kd and functional probabilities are predictions; its PDB-derived structures are a different evidence layer. Pep–pro pairs and Multipro records can share one PDB complex and peptide, so group them when splitting or counting independent examples. MHC ligand elution/T-cell response in IEDB is not a quantitative receptor Kd.

For AMP modeling, preserve reported weak/inactive measurements, match assay conditions and inspect homologous/synthetic-variant families across databases. For structural modeling, separate experimental coordinates from computed energies/functions and verify chain/assembly definitions. Propedia26 retains only the first conformation of an NMR deposition; that record does not preserve the full NMR ensemble. Its geometric interfaces and PISA packing assessments are evidence to inspect, rather than proof that every extracted pair is a biological interaction.

Read [public source metadata](../../../../citations/by-skill/peptide-assay-structure-evidence.md) when selecting a source or checking a database-specific assertion. Use the linked bibliographic records to locate the original source and inspect the passages supporting a database-specific assertion. Apply endpoint, condition, pairing and evidence-type checks to the caller's actual records. Report which source passages and checks were available; source association alone does not establish claim verification or live database availability.

## Applying the evidence to the requested task

Return the requested sequence/chemical-identity, assay or structure evidence with its own context; missing toxicity, stability or affinity labels remain unknown. Discovery origin and experimental validation are separate annotations, including for APD6 AI-discovered peptides.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/peptide-assay-structure-evidence.md)
