---
name: trajectory-contact-occupancy
description: "Measure how often residue pairs contact each other in a molecular trajectory, with a verified topology, explicit selection and periodic-distance handling."
---

# Measure residue contact occupancy

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

1. Match the trajectory to the producing topology and verify atom order, frame range and cell metadata. Select protein, ligand or solvent atoms deliberately. Name the distance definition, cutoff, units and sequence-neighbor exclusion before comparing runs.
2. Convert atom distances to one Boolean observation per residue pair per eligible frame. For an any-heavy-atom definition, use the minimum eligible distance for each residue pair. Retain the number of contact frames and denominator. CPPTRAJ nativecontacts residue maps and TotalFrac can sum multiple atom-pair contacts and exceed one; these are not the Boolean residue-pair occupancy. Use an explicit any-contact reduction, such as the documented resseries present convention, rather than interpreting a summed contact map as a probability. Handle missing or unobservable pairs separately.
3. Use the frame's periodic cell for minimum-image distances where the intended contact is within that cell. Include a lattice-translation control that is sensitive to disabled imaging, plus a direct distance cross-check on the selected pairs. Choose a cell algorithm that supports the actual box geometry.
4. Export a pair-keyed occupancy table and the frame/selection definitions. Interpret uncertainty using independent replicas or a correlation-aware estimate if the sampling supports it. A short tutorial trajectory can verify the implementation.

## Execution and evidence

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/trajectory-contact-occupancy.md)
