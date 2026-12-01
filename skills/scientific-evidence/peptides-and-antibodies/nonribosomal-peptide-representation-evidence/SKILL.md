---
name: nonribosomal-peptide-representation-evidence
description: "Preserve nonribosomal and noncanonical peptide chemical graphs, monomer stereochemistry, modifications, connectivity and annotation provenance when using Norine or peptide representations."
---

# Nonribosomal and noncanonical peptide representation evidence

Use when a peptide cannot be represented faithfully by a simple canonical linear sequence, or when Norine structure/annotation evidence needs to be interpreted. Natural NRP provenance, noncanonical chemistry, and biological activity are separate assertions. Do not infer biosynthetic origin or function from a structure alone.

## Establish scope and evidence authority

Read [public source metadata](../../../../citations/by-skill/nonribosomal-peptide-representation-evidence.md) and [public source metadata](../../../../citations/by-skill/nonribosomal-peptide-representation-evidence.md). Norine's maintainer-authored 2020 update describes a natural-NRP resource [N01]. It is not a complete registry of synthetic or ribosomal modified peptides. A synthetic cyclic N-methylated peptide can require the same representation care without belonging to Norine's stated biological scope. An absence from Norine is not negative evidence for existence or activity. The archived papers document historical practice; current release/schema and official manual access were not verified.

Keep database accession/release, compound names and aliases, original experimental publication, producing organism and biosynthetic evidence, monomer dictionary/version, structure source, reviewed/unreviewed status, extraction mode, curation conflicts and change history. Automated validation and expert review are different states. The update explicitly labels pipeline-added entries unreviewed and keeps entry histories [N03, N07]. Preserve this distinction when citing the database.

## Choose a faithful representation

Plain FASTA can convey an ordered unmodified linear canonical sequence if stereochemistry and termini are separately specified. It cannot encode arbitrary cyclization or attachment sites, branched topology, multiple crosslinks, D residues, noncanonical monomers, N-methylation, esters, lipid/sugar groups, end caps or unknown stereochemistry. Never replace an unresolved monomer with its natural analog and call the molecular identity preserved.

Represent the molecule using a validated stereo-aware atom graph (for example a properly parsed source SMILES/Molfile), alongside a monomer graph with explicit bond/attachment information. Monomer labels alone are insufficient: two residues can connect at different atoms. HELM requires the exact monomer definitions and attachment points [C04]; Norine notation can differ from PDB notation [N08]. Preserve dictionary conversions as explicit mappings, including unknown/unmapped cases.

For each monomer, retain identity, stereochemistry (`L`, `D`, achiral or unknown), side-chain changes and backbone modifications. Keep N-methylation on the correct residue, end groups and linkage types. For every edge keep both endpoints, attachment atoms or dictionary attachment names, and linkage type; preserve head-to-tail, side-chain cyclization, disulfide, ester and other crosslinks distinctly. Record disconnected components explicitly instead of silently dropping a salt, cofactor or covalently linked unit. Do not invent missing stereochemistry from an amino-acid name.

Synthetic example: `AGL` can be a simple linear tri-peptide. Adding a head-to-tail bond changes topology; changing `L-Ala` to `D-Ala`, replacing it with ornithine, adding N-methylation or capping an end changes chemical identity even if a coarse analog sequence stays `AGL`. A disulfide crosslink requires its actual sulfur attachments, not just a “cyclic” label.

## Validate cross-representation consistency

Compare the source atom graph with the monomer graph, explicit connections and monomer dictionary. Norine's update documents comparing inferred and stored monomeric graphs and reporting inconsistent structures [N04]. A canonicalized SMILES comparison can flag aliases/duplicates in a defined toolkit/version [N05], but different raw strings do not prove different molecules and identical coarse monomer graphs do not establish atom-level equivalence. The supplied stdlib guard does no SMILES parsing, graph isomorphism or stereochemical canonicalization.

Treat rBAN/Smiles2Monomers outputs as inferred structure mappings. The rBAN description includes fragmentation, monomer matching and discovery suggestions [N06]; suggested monomers require validation. Do not promote inferred mappings to measured activity, and do not confuse a database cross-reference with an independent experiment.

## Evidence and offline verification

An activity assertion needs original assay, target/organism, endpoint, unit, conditions, measured versus inferred status and publication lineage. A peptide's structural motif, database category or producing organism cannot establish activity or human efficacy. Permeability uses its own [assay-specific skill](../cyclic-peptide-permeability-evidence/SKILL.md).

Check these keys across splits, preserving unknowns. A duplicate from another database or a second replicate of one experiment is not an independent sample.

Check cyclic versus linear graphs, D/noncanonical/N-methyl monomers, modified/unknown ends, crosslinks, provenance and source/scaffold leakage explicitly. FASTA sufficiency is a conservative representation question; real-record chemistry still needs suitable external validation.

Retain Norine article attribution and noncommercial license terms; no underlying database reuse rights were verified by these article licenses.

Do not run it in the immutable archive. A later authorized rerun must preserve the track layout in a writable working copy; no helper was changed or executed during this review. Arithmetic, supplied metadata review and export do not require this old illustrative case suite as a prerequisite.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/nonribosomal-peptide-representation-evidence.md)
