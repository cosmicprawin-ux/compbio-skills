---
name: mmcif-biological-assembly
description: "Select, reconstruct, and verify a declared PDBx/mmCIF biological assembly while tracking chain copies, ligands, and operator provenance."
---

# Reconstruct and check a declared biological assembly

1. Record the deposition, model and assembly ID. Read the declared alternatives and assignment evidence when deciding which one fits the scientific task. Treat multiple plausible IDs as separate outputs.
2. Pair each assembly generator with its operator expression and source label asym IDs. Preserve an explicit mapping from source label and author chain to output label and operator. One author chain can contain several label asym IDs, including ions, ligands and waters. Check the component policy separately from the polymer count.
3. Use a library that supports the file's operator grammar. For non-identity or composed operators, independently spot-check transformed Cartesian coordinates and repeat-copy handling against the deposited operators. Save a new mmCIF and re-open it to check copy counts, polymer identities, component inventory and coordinate agreement.
4. Hand off the assembly ID, source digest, operator and chain map, any intentional filters and the verified export. Document assembly assignment uncertainty separately from file fidelity.

## Applicable decision details

Resolve each generator's exact source subchains and operator grammar, and inspect the installed library's matrix/vector representation rather than assuming a NumPy conversion. Verify nonidentity rotation/translation against independently calculated coordinates and repeat-copy mapping.

Retain both evidence scopes: the earlier 4BW7 exports used identity operators; the later native nonidentity assembly/export check exercised its recorded four operators. Neither alone certifies every composed operator grammar or biological assembly assignment.

Gemmi0.6.5 4BW7 identity-operator alternatives plus later recorded nonidentity four-operator/export readback; not all operator grammars or biological assignment certainty.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/mmcif-biological-assembly.md)
