---
name: well-tempered-metadynamics
description: "Audit well-tempered bias parameters, restart history and the conditions for interpreting a reconstructed free-energy surface."
---

# Audit well-tempered bias parameters, restart history and the conditions for interpreting a reconstructed free-energy surface

Bind the physical temperature, topology/coordinates, atom and CV definitions, periodicity, boundaries, Gaussian widths, hill interval, bias state and exact engine convention. Read the frozen detailed native procedure before reproducing an installed GROMACS/Colvars audit; its grid-bin and restart semantics are version-specific.

Distinguish the physical temperature T, bias temperature increment ΔT and dimensionless bias factor γ=(T+ΔT)/T. The original paper writes kB=1; for molar bias energies restore R. Hill damping is exp[−V/(RΔT)]. In the asymptotic well-tempered regime F(s)=−γV(s)/(γ−1)+constant. The asymptotic marginal CV distribution corresponds to T+ΔT; the underlying thermostat remains at T and the desired FES is at T. This effective CV sampling temperature does not prescribe heating the whole atomistic system. The source derivation assumes the microscopic degrees of freedom can equilibrate under the slowly changing bias. Confirm what the engine keyword represents before converting (MD-W01).

A finite bias snapshot is not automatically an equilibrium FES. Examine orthogonal slow modes, CV support and deposition-rate sensitivity; rapid CV coverage or a small visible hill does not certify unseen relaxation. Do not infer unbiased kinetics from the biased physical clock using this paper alone (MD-W02).

Keep native bias-history continuity separate from thermodynamic convergence. Require the producing checkpoint and matched bias/CV state, monotonically identified hills and retained boundary bias. Retain the actual no-grid bias-reset rejection for the historical installed profile; it is not a statement about all engines. Use the frozen grid-bin evaluator when comparing its reported grid potential/force; comparing a different continuous coordinate can create a false discrepancy.

Return parameter meanings/units, hill/checkpoint lineage, restart acceptance, CV/deposition sensitivity and the bounded scope of any FES statement. Native energy/force agreement and preserved history do not demonstrate PMF convergence, reweighting accuracy or physical kinetic rates.

[public source metadata](../../../../citations/by-skill/well-tempered-metadynamics.md) · [public source metadata](../../../../citations/by-skill/well-tempered-metadynamics.md) · [Portable numerical controls](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/scientific-analysis/ensemble-numerical-controls/SKILL.md)

For the archived GROMACS 2025.1/Colvars 2024-11-14 distance profile, the declared units are gromacs. The accepted gridded route uses CV boundaries 1–2 nm, 0.001 nm grid spacing, Gaussian sigma 0.01 nm, hillWeight 0.2092 kJ/mol, deposition every 10 steps, biasTemperature 1200 K, keepHills and useGrids on. At physical T=300 K these values are illustrative case settings, not a production recommendation or a PLUMED qualification.

Retain topology/atom mapping, PBC/group definitions, exact CV/bias inputs, seed, checkpoint and all hill/trajectory parts before a length-only extension. The native accepted 100→200-step profile retained 1.269925766 kJ/mol boundary bias. Its second-part Colvars text outputs/backups are separate parts with one shared boundary row; do not assume ordinary GROMACS append semantics.

The immutable audit helper takes --first, --second, --hills1 and --hills2. Its four-column inputs are step/CV/applied-force/bias-energy and step/hill-center/sigma/weight. Require chronological unique hills, matched boundary coordinate/clock and retained bias. In this build grid output is evaluated at q=lower+(floor((s-lower)/spacing)+0.5)*spacing; compare independent Gaussian energy/negative derivative and prior-bias hill damping at that same q. Grid agreement does not establish continuous-potential resolution accuracy.

The actual no-grid run resumed coordinates while loading zero hills and resetting bias; preserve its failed verdict. Installed NAMD 3.0b6/2.14 Colvars attempts also failed and remain outside the accepted historical route, without a universal claim about other NAMD builds. PMF convergence, reweighting and unbiased kinetics remain untested.

For the versioned detailed native recipe and illustrative case controls, use [native procedure](../../../../references/guide-86c8a42d163cf3b4.md). Its runtime values retain their historical scope.

GROMACS2025.1/Colvars2024-11-14 gridded distance engineering profile; actual no-grid bias-reset and NAMD failures retained; no converged/reweighted PMF or kinetics.

## Version and method applicability through 2026-11-29

Identify the bias library and integration interface independently of the engine version. [PLUMED 2.10.2](https://www.plumed.org/doc-v2.10/user-doc/html/_c_h_a_n_g_e_s-2-10.html), released October 19, 2026, fixes conditional GROMACS ENERGY-bias, checkpoint-state and MPI/replica-exchange behavior. Match the documented action/settings; energy-biased well-tempered-ensemble methods and OPES state-writing are distinct from ordinary CV WTMetaD/HILLS. Retain the archived Colvars distance/grid and no-grid-reset results as version-specific evidence. Do not infer restored bias or correct physical kinetics from successful restart. For PLUMED acceleration-factor restarts, preserve the required acceleration history as well as hills.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/well-tempered-metadynamics.md)
