---
name: resp-charge-provenance
description: "Use for assessing whether QM/ESP outputs and charge fits are eligible for ligand parameterization."
---

## Decision procedure

Bind the exact molecular graph, formal charge, spin, conformer and atom order to the QM route, method/basis, geometry optimization and ESP construction. Inspect convergence and normal termination in the actual producing output. An existing ligand.log filename is insufficient.

Trace ESP/grid files to that calculation and require fitting stages, restraint/equivalence constraints, atom mapping and total-charge checks. Pin the ESP surface/grid density, orientation handling and restraint weights to the actual implementation: Amber 26 QUICK uses a denser grid with a matching RESP reweighting convention, so a generic RESP label does not make different grid/fit protocols equivalent.

For multiconformer fits retain conformer weights and shared constraints. Keep AM1-BCC, RESP and other charge models explicitly distinct.

Incomplete logs remain archive leads; do not manufacture missing ESP values or certify a completed derivation from a charge file alone. The tested simple ions use AM1-BCC/SQM and do not validate a RESP workflow.

## Required output

Produce a decision receipt containing input identities, settings/transformations, accepted and rejected artifacts, metric/units, evidence links and an explicit scope or missing prerequisite.

## Evidence and sources

- [https://ambermd.org/antechamber/ac.html](https://ambermd.org/antechamber/ac.html)

Source-backed QM/ESP/fit provenance review with incomplete archive leads; AM1-BCC simple-ion cases do not qualify a native RESP derivation.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/resp-charge-provenance.md)
