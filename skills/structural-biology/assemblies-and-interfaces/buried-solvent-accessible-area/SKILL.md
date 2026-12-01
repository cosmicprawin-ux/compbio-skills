---
name: buried-solvent-accessible-area
description: "Compute buried solvent-accessible area from bound coordinates with consistent atom sets, radii, probe size, and a declared interface-area convention."
---

# Compute buried solvent-accessible area

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Specify the assembly, model, partners, alternate conformers, and atom-selection policy. Record treatment of hydrogens, water, ions and cofactors. Use the same coordinates and identities for each isolated partner and the combined complex. If apo-to-holo exposure is the question, define and label that calculation separately.
2. Choose a SASA algorithm, radii and probe radius. Record units and numerical sampling. Check the effect of increasing point density, especially when reporting per-atom or per-residue differences.
With Biopython ShrakeRupley, compute writes fresh `.sasa` attributes on atoms and requested parent entities. Save isolated-partner areas before a complex calculation reuses the objects. Audit all element radii explicitly because the implementation supplies a fallback for unlisted elements. Record the installed source revision along with the radii and point density.
3. Compute each component's buried area as isolated SASA minus its SASA in the complex. Report each component and their sum. If using half the sum as an interface convention, label it explicitly. Inspect residues or atoms with unexpected changes and keep the atom-level receipt.
4. Check the implementation on an analytic isolated or overlapping-sphere case and a separated-partner control. A geometric buried-area estimate does not quantify affinity.

[Biopython Shrake–Rupley implementation](https://github.com/biopython/biopython/blob/master/Bio/PDB/SASA.py)

## Additional decision checks

- For protein-protein docking beyond peptide refinement, read [public source metadata](../../../../citations/by-skill/buried-solvent-accessible-area.md). For protein-protein docking identify biological assemblies and partner stoichiometry, conformer/construct identity, missing interfaces and interface evidence.

These checks preserve the original native/evidence scope.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/buried-solvent-accessible-area.md)
