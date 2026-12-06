---
name: amber-minimization
description: "Run and verify a bounded native Amber minimization from a matched periodic topology and coordinate pair."
---

# Amber minimization and coordinate readback

1. Verify the input pair matches the preparation record. Check the topology particle count, initial coordinates, and periodic box before launching. For an orthorhombic box, ensure the nonbonded cutoff is shorter than half the smallest box dimension.
2. Run the native sander executable with a minimization input and a new output directory. Save the exact topology and coordinate provenance, MDOUT, and the new restart coordinate file.
3. Read the native minimization table. Record the first and final reported energies, the units, final cycle and finite values. Reopen the output coordinate file against the original topology and verify the expected count and periodic box.
4. For the standard Amber minimizers, record maxcyc, ntmin/ncyc and the actual stopping reason. Amber drms tests the RMS of Cartesian energy-gradient components in kcal mol⁻¹ Å⁻¹; it is not GROMACS emtol, which tests maximum force. An energy decrease or reaching maxcyc does not establish the requested gradient convergence. For a subsequent simulation, assess convergence and record the state carried by this file.
   A minimization outputs coordinates for the next stage. MD restart options also depend on whether the file carries velocities from dynamics.

100-cycle native sander capped-alanine minimization/readback; energy decrease is not general force convergence.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/amber-minimization.md)
