---
name: membrane-lipid-trajectory-analysis
description: "Interpret membrane area and lipid mobility with geometry, observable and finite-size limits."
---

# Review a membrane and lipid trajectory

Use the scientific procedure below with an execution profile selected for the actual runtime and site. Consult the source metadata for the scope of earlier evidence.

1. Pin the coordinate topology, atom ordering, cell for every frame, lipid residue groups, headgroup sites, and membrane orientation. Use a whole-molecule representation before forming headgroup or lipid centres. Check units and trajectory time metadata before assigning physical time.
2. Establish leaflet assignment with periodic geometry. For a flat orthorhombic bilayer oriented along z, a periodic gap can establish a contiguous slab when the water gap is unambiguous. Check the two population counts and their separation and compare with a wrapped or translated reference. For substantial curvature or undulations, use a local or connectivity-based leaflet definition. Report how you handle lipids near the midplane and possible leaflet changes.
3. Compute projected area per lipid from each frame's in-plane area and each leaflet's lipid count. This quantity is an average over the footprint. For protein-containing, curved or mixed membranes, state how the area and any species-specific or local areas are defined. Identify the planes or sites used to define thickness.
4. Inspect time dependence, detectable leaflet reassignment, frame and replica counts, and uncertainties for production analysis. Validate the implementation with known geometry, a boundary-split control and an unresolved single-plane control.

[LiPyphilic leaflet methods](https://lipyphilic.readthedocs.io/en/latest/reference/analysis/leaflets.html), [LiPyphilic thickness methods](https://lipyphilic.readthedocs.io/en/latest/reference/analysis/memb_thickness.html)

## Additional decision checks

- For membrane system preparation and equilibration, read [public source metadata](../../../../citations/by-skill/membrane-lipid-trajectory-analysis.md). Treat membrane construction as its own input contract: lipid species and leaflet counts, protein orientation, water/ion/force-field compatibility and cell geometry.

These checks preserve the original native/evidence scope.

## Additional interpretation

Retain whole-molecule/periodic geometry, topology/timebase, leaflet membership and boundary-split/translated/single-plane controls. Original idealized zero-time frames remain geometry-only evidence.

Label projected area per lipid with per-leaflet counts and definition. Review the planar symmetric expression for undulating, asymmetric, mixed or protein-containing membranes; species/local areas are distinct (MC-M02).

Where available compare direct scattering form factors, distinguishing them from inferred model-dependent areas. Neither typical APL nor a quoted fluctuation timescale is a universal value or production-duration gate (MC-M02).

For diffusion resolve periodic jumps and lag-time regime before an MSD slope interpretation. Report in-plane/transverse dimensions and finite-size sensitivity with phase/force-field context. This revision does not compute a hydrodynamic correction or infer diffusion from the geometry illustrative case (MC-M03).

Return definitions, geometry/statistics, finite-size limits and comparison evidence separately.

[Source-located decisions](../../../../references/guide-dd6e5873da82b1f9.md) · [public source metadata](../../../../citations/by-skill/membrane-lipid-trajectory-analysis.md)

Source materials and tools retain their own rights.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/membrane-lipid-trajectory-analysis.md)
