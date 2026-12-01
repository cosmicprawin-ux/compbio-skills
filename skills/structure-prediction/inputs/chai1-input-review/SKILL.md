---
name: chai1-input-review
description: "Review Chai-1 FASTA-style entity types, unique names, protein sequence and ligand inventory before prediction."
---

# Review Chai-1 inputs

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Read each entity type, unique name and payload from the version-specific FASTA-style format. Match the protein to the checked sequence. Verify chemical payloads independently of their entity name.
2. Compare apo and holo inventories against the intended experiment. A ligand-absent state may retain ions or cofactors. Confirm shared components and the exact entity added or removed between the cases.
3. Record the provenance and matching names for any supplied MSA or template information and any optional inputs. Preserve the original FASTA and report a mismatch at the entity level before downstream use.

In the [pinned native examples](https://github.com/chaidiscovery/chai-lab/blob/27e6055bed9e2abeb455674108aaec453a42d84e/examples/predict_structure.py), headers use entity types and unique names, such as `>protein|name=...` and `>ligand|name=...`; ligand sequence fields contain SMILES and modified polymer residues use parenthesized CCD codes. For covalent ligands, preserve the exact atom-name mapping and leaving-atom representation. The [covalent input guide](https://github.com/chaidiscovery/chai-lab/blob/27e6055bed9e2abeb455674108aaec453a42d84e/examples/covalent_bonds/README.md) automatically removes certain glycan hydroxyl leaving groups but requires non-sugar SMILES without leaving atoms. It also states that specifying intra-chain bonds such as disulfides was not trained or evaluated. Confirm chemical connectivity in the output rather than assuming parsed restraints guarantee it.

## Related execution and review

[Full model workflow](../../predictors/chai1-prediction-workflow/SKILL.md) records environment, preprocessing, execution, output and evidence boundaries beyond this input check.

## Additional decision checks

- For broader input chemistry/stoichiometry and output pairing, read [public source metadata](../../../../citations/by-skill/chai1-input-review.md). Bind input constructs, copies, ligand states and ions to actual output components using tool-specific chain/token/atom mappings.

These checks preserve the original native/evidence scope.

## Practical contract and result

For the retained SLC6A8 illustrative case both 557-residue inputs include two sodium ions and one chloride; only the holo input includes creatine. This illustrates why apo does not mean ion-free. The archived native exporter can use generic ligand names, so bind mmCIF and score NPZ by model index and verify composition/element counts against the input receipt. Return the typed entity/name/payload inventory, apo/holo delta and optional MSA/template mappings. Input validation remains useful without running prediction.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/chai1-input-review.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/chai1-input-review.md)
