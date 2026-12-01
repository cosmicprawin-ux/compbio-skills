---
name: membrane-protein-bilayer-construction
description: "Construct a justified membrane/parameter handoff while preserving packing and penetration controls."
---

# Construct a justified membrane/parameter handoff while preserving packing and penetration controls.

Retain component/atom-order/ion/cell contracts, orientation provenance, ring/protein-surface penetration checks and failed-builder history. Construction, relaxation and stationary membrane validation remain distinct.

Choose leaflet composition and orientation from the biological setting and expose simplifications. The source hDAT mixture is a case example. Pin compatible protein/lipid/ion/solvent/ligand models and inventory missing or analogy-derived chemistry before assembly (MC-M01).

Generated topology, native preprocessing and minimization do not establish biological composition or parameter transferability. Inspect nonstandard chemistry rather than silently assuming a general force field covers it.

Return composition rationale, parameter/component identities, unsupported chemistry and mapping/packing findings with a compatible relaxation handoff. Historical results retain their illustrative case scope.

## Component identity and spatial handoff

Start from a prepared protein with declared chemical state, mapping and orientation; for CG systems retain secondary structure and elastic-network choices. Pin the builder commit and actual compatible protein/lipid/solvent/ion/ligand definitions. A family label does not justify mixing Martini 2/3 or atomistic/CG models. Preserve custom templates, biases and parameter overrides; do not discard unsupported chemistry to make preprocessing succeed.

Record requested box, leaflet populations, placement, solvent/ions and seed where supported. Treat generated topology as a template: check every include, molecule name/count, atom/bead order, charge and ion balance against written coordinates. Declare ion-name aliases consistently. Reopen processed topology and coordinates and independently reconstruct declared molecule boundaries, residue/name/index maps and charge sums; inspect overlaps and leaflet/headgroup geometry.

Support actual three-field and nine-field orthogonal GRO records; use the full matrix for a triclinic cell rather than truncating it to diagonal lengths. GRO lacks an independent chemical bond graph and explicit molecule type: template-bound residue/name agreement is not independent chemical-identity proof. Retain ring/protein-surface penetration controls; distance-only clash checks can miss topological crossings.

Verify source molecule counts/order, residue identities and counterion balance. Distinguish checkpoint-carried velocities from stage-relative versus absolute clocks; summing short stage durations does not prove uninterrupted time or a stationary membrane. Separate construction, restrained relaxation and physical composition/insertion validation.

For the versioned detailed native recipe and illustrative case controls, use [native procedure](../../../../references/guide-d0beaa15936be7d9.md). Its runtime values retain their historical scope.

KALP23/POPC2573-bead construction and0.4ps stage mechanics with mapping/ion negatives; no receptor equilibrium/insertion/physiological composition claim.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/membrane-protein-bilayer-construction.md)
