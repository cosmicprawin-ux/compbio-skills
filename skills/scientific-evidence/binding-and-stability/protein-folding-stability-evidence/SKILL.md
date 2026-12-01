---
name: protein-folding-stability-evidence
description: "Select and reconcile protein folding stability and mutation evidence while retaining assay models, sign conventions and source overlap."
---

# Protein folding stability evidence

Identify whether the question concerns folding/unfolding ΔG, mutation ΔΔG, Tm, ΔTm, thermal/protease half-life or a proxy assay. Keep these as distinct endpoint families. ProThermDB and the curated stability databases retain experimental conditions; ProtaBank contains heterogeneous engineering data; MegaScale uses a particular high-throughput proteolysis inference framework. Read the matching method/quality-filter passages rather than treating every number as a calorimetric free energy.

Preserve native construct/domain boundaries, reference sequence, residue mapping, mutation set, assay model, temperature, pH, buffer, denaturant and units. Define whether ΔG is unfolding or folding and whether ΔΔG is mutant minus reference or its negative. Normalize only when the source convention is known. Tm or ΔTm alone cannot be converted into ΔΔG without additional thermodynamic information and justified assumptions. Do not equate serum/protease half-life to equilibrium folding stability.

FireProtDB 2.0 changes the older schema: it contains absolute and relative measurements, wild types, domains, designed proteins and multi-site/indel changes. Do not apply a v1 single-point-only rule to v2. Preserve provenance through ProTherm/ProtaBank/MegaScale/other upstream studies and do not count their reappearance in an aggregator as independent samples. ThermoMutDB structural or FoldX annotations are computed enrichment, distinct from experimental labels. FireProtDB imports also include Human Domainome cellular-abundance data; an imported abundance phenotype is not directly an equilibrium folding free energy.

For comparison or training, first freeze endpoint, sequence/background mapping, conditions and assay quality requirements. Report retention by independent sequence family, source study and experimental unit after filtering, with unknowns explicit. Mutation rows are not independent protein families. Use source-resolved conflicting observations and family/study-aware splits before selecting an aggregation rule.

Read [public source metadata](../../../../citations/by-skill/protein-folding-stability-evidence.md) when selecting a source or checking a database-specific assertion. Use the linked bibliographic records to locate the original source and inspect the passages supporting a database-specific assertion. Apply endpoint, condition, pairing and evidence-type checks to the caller's actual records. Report which source passages and checks were available; source association alone does not establish claim verification or live database availability.

## Applying the evidence to the requested task

For ProThermDB, separate purified-protein CD/DSC/fluorescence from whole-cell TPP/LiP assays and their inference models. Its stated unfolding-free-energy convention uses positive ΔΔG/ΔΔGH2O/ΔTm for stabilization; preserve the resource convention explicitly and do not transfer it to binding or other resources. The archived resource harmonized free-energy units to kcal/mol and temperature to °C; verify the actual exported fields. Verify actual WT/construct mapping; reported aggregate construct agreement does not certify an individual row.

For MegaScale, preserve the proteolysis inference assumptions, including unfolded-state cleavage susceptibility, folded-state protection and rapid exchange relative to cleavage. Its Bayesian intervals quantify finite sequencing-count uncertainty and omit model and protease-concentration uncertainty; retain dynamic-range censoring and quality filters.

Keep temperature/heat-capacity assumptions when comparing Tm/ΔTm with free energies. Do not present summed single-mutant effects as measured multi-mutant stability without evaluating epistasis. For stability benchmarks, retain sign/source corrections, homolog/training overlap and separate direct/reverse roles; reverse mutations are not independent new measurements and reverse structures may be modeled. Report antisymmetry and destabilization bias with direct, reverse and combined results separately.

An unknown sign blocks normalization of the affected field, while source inventory and unresolved-row reporting remain valid.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/protein-folding-stability-evidence.md)
