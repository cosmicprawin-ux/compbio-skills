<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Resource selection and evidence interpretation

Use the following resource-specific object meanings and identifiers. Read only the corresponding saved evidence needed for the request. A source receipt marked shell, challenge, unavailable or metadata-only does not support uninspected full-text claims.

## RCSB PDB / PDBe / wwPDB

Kind: mixed.

PDB atomic structural models and experimental/validation metadata; RCSB also integrates computed models and external annotations; PDBe is another wwPDB access partner.

Preserve: PDB accession/revision; entity, chain and assembly; source experiment and linked EMDB/BMRB; distinguish IHM and computed-model provenance.

Usable sources: pdb-doc-1, pdb-doc-2, pdb-data-api-doc, wwpdb-policy.

Source-grounded claims: pdb-external-rights.

## BMRB

Kind: mixed.

Empirical and derived biomolecular NMR data; assignments, shifts, constraints and associated metadata are distinct record types.

Preserve: BMRB accession/revision, exact molecule/construct and sample conditions; link PDB models without multiplying independent experiments.

Usable sources: bmrb-doc-1, bmrb-api-readme, bmrb-paper-web-excerpt.

Source-grounded claims: bmrb-empirical-derived.

## EMDB

Kind: experimental.

Reconstructed 3D EM volumes/maps and metadata, distinct from fitted atomic models and raw input images.

Preserve: EMDB accession/version and associated PDB/EMPIAR IDs, map processing and local validation.

Usable sources: emdb-doc-1, emdb-doc-2.

Source-grounded claims: no narrow saved claim yet; consult documentation and preserve uncertainty.

## EMPIAR

Kind: experimental.

Raw bioimaging image collections and certain 3D datasets underpinning reconstructions; collection is not a single atomic model.

Preserve: EMPIAR accession/DOI and related EMDB/PDB experiment; image-set level metadata.

Usable sources: empiar-doc-1, empiar-about, empiar-policy.

Source-grounded claims: empiar-raw-images.

## Required evidence output

Keep author-created scientific cautions distinct from direct quotations or database guarantees. Report missing information and whether it prevents a conclusion.

## Adjacent tracks

Binding/stability/peptide and compound/drug/variant/disease sources are maintained in sibling tracks. Crosslink the actual assay or assertion rather than translating structure, MD or electronic-energy evidence into an unsupported measured activity or clinical claim.
