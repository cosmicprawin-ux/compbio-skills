---
name: predicted-structure-evidence
description: "Select and interpret AlphaFold DB, ModelArchive, 3D-Beacons and ESM Atlas models using model category, sequence mapping and confidence provenance."
---

# Predicted Structure Evidence

Use this skill to assess predicted structural evidence, retrieve its documentation or choose a structural model provider. Read [resource-selection.md](../../../../references/guide-3ea51c81946fd2d0.md) for the selected resource and [public source metadata](../../../../citations/by-skill/predicted-structure-evidence.md) for exact saved evidence.

AlphaFold DB and ESM Atlas provide predictions; ModelArchive is a deposition archive for computational models; 3D-Beacons federates model providers and categories. Preserve provider identifiers and model category. A model found through 3D-Beacons, RCSB and its original provider remains one underlying model. Federation is an access layer, not independent validation.

Match the exact sequence/isoform, construct, species, residue numbering and coverage. Record model version/method and confidence definitions. pLDDT describes local prediction confidence; PAE helps assess relative placement of regions/domains. Neither is an experimental observation or a general measure of physical flexibility. Do not treat a low pLDDT region as confirmed disorder or a high pLDDT pocket as proven ligand binding. Check interface/complex-specific confidence separately where supplied.

For ModelArchive, inspect the depositor's modelling method, inputs, template provenance and stated expected accuracy; accessibility can vary by entry. Its deposition checks include metadata/model consistency, while confidence is not itself a rejection criterion; an accession or valid ModelCIF is not an accuracy certificate. For ESM Atlas, distinguish metagenomic sequence provenance from experimentally verified protein identity or function. Database model coverage is not a census of experimentally established proteins.

Return source category, exact sequence mapping, per-region confidence/coverage limits, upstream dependencies and the inference the model can support. Separate geometric hypotheses from functional/clinical claims. A plausible structure does not establish mutation pathogenicity, affinity or catalytic function. For measured structural data route to experimental-structure-evidence; for experimental ensemble constraints route to solution-ensemble-evidence.

## Applying the evidence to the requested task

A model/confidence mapping audit can report sequence coverage and stated confidence without experimental validation. Keep the claim at that level, recording uncertain provider identity/category or missing regions rather than converting them into a biological verdict.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/predicted-structure-evidence.md)
