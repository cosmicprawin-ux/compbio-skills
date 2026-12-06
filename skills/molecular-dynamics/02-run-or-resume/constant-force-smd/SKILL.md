---
name: constant-force-smd
description: "Constant-force pulling with native GROMACS, signed-force and bias-energy readback, and checkpoint continuation."
---

## Constant-force readback procedure

Declare distance versus COM groups, atom order and resolved PBC. In native GROMACS constant-force distance pulling use U=k*r and scalar F=-k; for example k=-10 kJ/mol/nm implies +10 kJ/mol/nm (about16.60539 pN). For pull-coord1-type=constant-force, pull-coord1-init and pull-coord1-rate are unused. Changing either does not create a moving restraint. Choose umbrella pulling for a moving harmonic reference.

Never transfer a NAMD kcal/mol/angstrom number without conversion. Validate NDX bounds/uniqueness/nonempty groups and every thermostat/output-referenced group. For unaveraged per-step readback, explicitly set pull-nstxout and pull-nstfout and declare pull-xout-average/pull-fout-average; inspect table legends and the actual energy term (for example COM-Pull-En.) rather than assuming a menu label.

Compare aligned pull coordinate/force times and units, finite rows, signed force and engine bias energy using the actual energy-term name. Scalar work F*(r_final-r_initial) is not equilibrium free energy; thermal motion need not extend monotonically. For continuation preserve explicit pull-output filenames, checkpoint offsets and unchanged prefixes.

Choose tolerances/sample counts from the declared protocol rather than copying an earlier example.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/constant-force-smd.md)
