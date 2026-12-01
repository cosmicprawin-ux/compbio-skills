<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Resource selection and evidence interpretation

Use the following resource-specific object meanings and identifiers. Read only the corresponding saved evidence needed for the request. A source receipt marked shell, challenge, unavailable or metadata-only does not support uninspected full-text claims.

## AlphaFold Protein Structure Database

Kind: computational.

Predicted structural models and confidence metrics mapped to protein sequence; no measured affinity/pathogenicity labels implied.

Preserve: UniProt accession/isoform, sequence checksum/coverage, model identifier and release, confidence definitions.

Usable sources: afdb-confidence-training.

Source-grounded claims: afdb-local-confidence, afdb-interdomain-confidence.

## ModelArchive

Kind: computational.

Deposited computational macromolecular models with modelling provenance and reported expected accuracy; access can vary by entry.

Preserve: ModelArchive accession/DOI, depositor method/version/templates and exact construct.

Usable sources: modelarchive-web-excerpt.

Source-grounded claims: modelarchive-computed.

## 3D-Beacons

Kind: index.

Federated index/API over experimental models, computed structures and ensembles; preserve model_category and original provider.

Preserve: Provider + model_identifier + category + mapped residue segment; a federated copy is not new evidence.

Usable sources: 3dbeacons-doc-1, 3dbeacons-doc-2.

Source-grounded claims: beacons-categories.

## ESM Metagenomic Atlas

Kind: computational.

Predicted metagenomic protein structures and model confidence/sequence metadata.

Preserve: MGnify/atlas sequence identifier and sequence checksum, model release; sequence/function provenance remains predicted or uncertain.

Usable sources: esm-atlas-doc-2.

Source-grounded claims: esm-release-provenance.

## Required evidence output

Keep author-created scientific cautions distinct from direct quotations or database guarantees. Report missing information and whether it prevents a conclusion.

## Adjacent tracks

Binding/stability/peptide and compound/drug/variant/disease sources are maintained in sibling tracks. Crosslink the actual assay or assertion rather than translating structure, MD or electronic-energy evidence into an unsupported measured activity or clinical claim.
