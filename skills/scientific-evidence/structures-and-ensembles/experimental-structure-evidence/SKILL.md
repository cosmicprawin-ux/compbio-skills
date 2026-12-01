---
name: experimental-structure-evidence
description: "Choose and interpret PDB, BMRB, EMDB and EMPIAR evidence, distinguishing atomic models, NMR observables, reconstructed maps and raw images."
---

# Experimental Structure Evidence

Use this skill when a request needs structural evidence or a source for experimental structural records. Begin with [resource-selection.md](../../../../references/guide-86e11ebbd5a47dee.md) and the applicable entries in [public source metadata](../../../../citations/by-skill/experimental-structure-evidence.md). Use the citation map to distinguish direct source statements from scientific interpretation.

Route the evidence by its physical object: PDB provides atomic structural models with experiment and validation metadata; BMRB holds NMR data, including empirical and derived fields; EMDB holds reconstructed volumes and related metadata; EMPIAR holds underlying image data and certain volume imaging collections. A linked PDB model, EMDB map and EMPIAR image collection can describe one experiment. Record the links instead of counting three independent experiments.

Before interpreting a structure, preserve accession/revision, organism, construct, chain/entity mapping, engineered mutations, ligands, assembly choice, experimental method and conditions. Inspect method-appropriate validation and local support at the site of interest. Missing residues, occupancy, alternate conformations, model completeness and local fit qualify coordinate interpretation. A missing atom is not proof that the atom or interaction is biologically absent.

RCSB integrates computed models and external annotations. The service through which an item was found does not determine whether it is experimentally supported. PDB-IHM records may be present in PDB infrastructure; route their integrative evidence to solution-ensemble-evidence. For AlphaFold/ModelArchive/ESM models use predicted-structure-evidence.

Return a compact evidence table with object type, source/parent experiment identifiers, measured versus reconstructed/modelled content, relevant validation, limits and supporting source locator. Report documentation-defined API semantics as documentation, not as a successful live query. Do not infer affinity, mutation pathogenicity, kinetics or biochemical activity from a coordinate alone. Crosslink quantitative assays to the binding/stability track and variants/disease assertions to the compounds/variants track.

## Applying the evidence to the requested task

For a single-object retrieval or annotation, report the supported object and its parent links. Missing complementary maps, raw images or assays limits the corresponding inference; it does not prevent identifying the available deposition.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/experimental-structure-evidence.md)
