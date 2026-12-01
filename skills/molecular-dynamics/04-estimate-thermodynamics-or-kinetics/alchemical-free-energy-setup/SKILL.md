---
name: alchemical-free-energy-setup
description: "Audit alchemical chemical-state and cycle contracts, then distinguish setup defects, missing analysis data and sampling failures before interpreting binding free energies."
---

# Audit an alchemical free-energy setup

Read [decision evidence and limits](../../../../references/guide-46a7748693002482.md) for the relevant branch. Preserve the chemical, cycle and native-input checks below when applying that branch.

Define the requested quantity, endpoint direction, physical legs and decision metric first. Pin chemical/protonation/tautomer states, atom mapping, topology/coordinates, force-field and solvent versions, temperature, net charges and assay conditions. Distinguish relative transformations from absolute decoupling, identifying restraint, standard-state, symmetry/multiple-pose and charge corrections. Unresolved chemistry or a missing cycle term is a setup gate; resolve it or bound its effect before interpreting affinity.

Use the observations below to choose the next check. The scientific interpretation is source-grounded; the explicit routing and report statuses are local workflow design.

| Observation | Decision | Verification before upgrading the claim |
| --- | --- | --- |
| Wrong molecule/state, nonfinite schedule/energy, inconsistent component lengths, units or endpoint Hamiltonian | Stop estimation; repair the producing input or extraction. Finite entries alone do not prove the intended interactions change. | Reopen native resolved inputs at every state; verify endpoint direction, coupling copies, intramolecular terms and version-supported soft-core treatment. Repeat endpoint/intermediate smoke and wrong-molecule negative control in a derived workspace. |
| Required foreign-state energies or sampled windows are absent after the chosen time cut | Mark estimator support **unknown/incomplete**, not zero overlap. TI needs its own derivative/integration contract; do not demand MBAR inputs for every estimator. | Inventory retained counts by producing state, evaluated state, leg, repeat, time and units. Restore missing data or choose a justified compatible estimator. Do not fabricate matrix entries. |
| An estimator-supported path disconnects after burn-in although the all-data estimate looked stable | Withhold a supported end-to-end estimate; investigate the particular failing intervals and the path. Early bridge samples can be nonequilibrium. | Recompute support and uncertainty on retained data and examine forward/reverse cumulative estimates. If changing intermediate states is justified, verify the revised path with newly equilibrated samples; added states alone do not establish convergence. |
| Support is present but forward/reverse estimates, starts or individual legs disagree | Treat conformational, hydration or equilibration failure as unresolved. Diagnose solvent and complex legs separately; extra lambda states may not cross a slow conformational barrier. | Inspect alternative starting conformations, explored basins, time dependence and repeat variation. Use redundant cycles to detect inconsistency; closure neither identifies a unique bad edge nor proves accuracy. |
| A small reported BAR/bootstrap uncertainty accompanies stable-looking curves | Interpret it as uncertainty conditional on observed support and the correlation treatment, not unseen-state coverage. | Record uncertainty definition, blocks/decorrelation, retained sample counts and independent starts. Seed repeats can remain in the same basin. |
| Buried-water occupancy differs across starts or lambda states | Treat hydration as a possible slow variable. Water placement and water-distribution analysis do not supply exchange sampling. | Examine occupancy equilibration and use any accelerated equilibrium method only with its equilibrium contract; nonphysical MC moves cannot yield physical exchange kinetics. |
| Experimental agreement is requested | Match assay mechanism/conditions and target/chemical-series applicability. Separate ranking from magnitude error and disclose experimental calibration/offset inputs. | Compare the requested metric without counting fitted experimental offsets as independent prediction. Longer sampling may improve error without improving ranking. IC50-derived relative labels need compatible assay conditions and mechanism. |

Return a compact record: observation and artifact locator; status (**setup blocked**, **analysis incomplete**, **sampling unresolved**, or **ready for the stated next check**); chosen remedy and rationale; verification artifact; unknowns and decision-limiting uncertainty. These statuses are local reporting labels, not universal release criteria. Do not transfer a schedule or numerical threshold from one molecule class or engine to another.

Validate supplied overlap-matrix dimensions, symmetry/support convention and graph connectivity under explicit state identity. Connectivity is a graph fact, not overlap estimation from trajectories or convergence. Native readback, small estimator errors and syntactic consistency do not establish affinity accuracy or model utility; public citation metadata is bibliographic only.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/alchemical-free-energy-setup.md)
