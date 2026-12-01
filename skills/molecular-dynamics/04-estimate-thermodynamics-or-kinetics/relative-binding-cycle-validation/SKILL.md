---
name: relative-binding-cycle-validation
description: "Audit relative binding free-energy cycles using paired complex and solvent transformations, atom mapping, endpoint direction, overlap and network closure."
---

# Validate a relative binding free-energy cycle

1. Confirm that A→B uses the same chemistry, mapping, protonation and stereochemistry in both legs. Check one-to-one mapping, elements, bond orders, charge-changing cases and symmetric poses. Inspect mapped geometry in the coordinate frame used for the simulation. Include cofactors, modeled residues and pose provenance when needed to reproduce the calculation. For a hybrid topology, inspect retained dummy–core bonded terms and the endpoint factorization/cancellation assumptions in the selected protocol version. A valid atom map and closed network do not demonstrate that dummy-group free energies cancel between environments; the archived OpenFE protocol documentation explicitly flags this conditional source of systematic error.
2. Require named complex and solvent legs, explicit endpoint direction, consistent units, the source repeat and uncertainty conventions, and finite estimates. Recompute ΔΔG(A→B) as ΔG_complex(A→B) minus ΔG_solvent(A→B). Verify reversal changes the sign. Missing legs, swapped legs and units need to fail explicitly. Preserve independent-leg statistics and any covariance if the design used paired estimates.
3. Review estimator settings, overlaps, effective sample counts and replicates by leg before comparing with experiment. For a connected network compute signed cycle residuals from the original edge estimates. Record residuals alongside the actual uncertainty model. A network fit or geometric closure alone cannot validate an individual edge.
4. Report the illustrative case revision, source protocol, units, mapping decisions, controls and any residuals. Distinguish archive readback from new simulation and independent calculation of estimator uncertainty.

## Decisions carried into this core

For a network, orient every edge explicitly and retain pose/symmetry and charge-changing treatment with the source leg estimates. Published 80-edge arithmetic replay and eight cycle checks are archival evidence, not newly sampled bound/solvent simulations. A requested sign/unit arithmetic audit can be reported with missing sampling evidence labeled; reserve a binding-convergence claim for supported leg-level overlap, effective samples and repeat consistency.

Published-edge arithmetic or symmetry-map consistency is not newly sampled binding, uncertainty re-estimation or experimental validation. Keep each endpoint/map, edge direction, uncertainty source and network dependency explicit.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/relative-binding-cycle-validation.md)
