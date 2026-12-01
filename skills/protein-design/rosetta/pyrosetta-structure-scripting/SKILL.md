---
name: pyrosetta-structure-scripting
description: "Write PyRosetta pose/score/mover workflows with explicit initialization, residue maps and reproducible artifact export."
---

# PyRosetta pose and protocol scripting

General method guidance. Use the linked execution profile for tested scope, site paths, runtime settings and evidence.

Existing licensed PyRosetta build, initialization options, input pose, scorefunction, task factory/movemaps/constraints and output plan.

1. Verify build/Python/OS compatibility and the user-authorized license before setup; do not infer entitlement from public notebooks.
2. Initialize once with recorded options and load a copied prepared structure. Preserve PDBInfo and chain/residue mappings before editing.
3. Set scorefunction, packing task, move permissions and constraints explicitly before applying a mover.
4. Export coordinates and scores with the script, options, seed and residue map; reload/check identities after serialization where supported.

## Model and runtime details

[public source metadata](../../../../citations/by-skill/pyrosetta-structure-scripting.md) for architecture, release differences, examples and the tested boundary.

No separate runtime or forward pass established in this wave.

The public notebooks are reference material, not an installed PyRosetta environment. No PyRosetta native import or mover execution was performed.

## Additional decision checks

- For rosetta protocol and score interpretation, read [public source metadata](../../../../citations/by-skill/pyrosetta-structure-scripting.md). Record scorefunction/database, residue parameters, constraints, movable regions, seed and decoy identities.

These checks preserve the original native/evidence scope.

## Practical contract and result

Compare score changes only within the same declared scorefunction, database, residue parameters, constraints and sampling protocol. A relaxed pose score is not calibrated binding affinity. Return the executable script and initialization options, input/output hashes, PDBInfo residue map, movable/packable regions, seed, scorefunction and exported score/coordinate records. Public notebooks and native Rosetta results do not establish that PyRosetta imported or ran.

Locally consolidated instructions retain upstream paper, software, data and weight authorship/rights. [public source metadata](../../../../citations/by-skill/pyrosetta-structure-scripting.md) records changes and actual inspected sources; the public citation page supplies source context.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/pyrosetta-structure-scripting.md)
