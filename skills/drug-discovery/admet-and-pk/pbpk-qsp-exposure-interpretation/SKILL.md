---
name: pbpk-qsp-exposure-interpretation
description: "Plan and audit PK-Sim/MoBi PBPK or QSP exposure simulations with explicit species, physiology, compound data, compartment semantics, units and parameter identifiability."
---

# PBPK and QSP exposure interpretation

Use when relating a specified dosing regimen to exposure or constructing a documented systems-pharmacology model. PK-Sim supplies whole-body PBPK structures and physiological building blocks; MoBi permits detailed model modification. The model and its required input evidence come before a simulated curve. This skill does not give patient-specific dosing or clinical advice.

## Required inputs

Specify chemical entity/form, molecular weight where molar conversion is needed, species/population and physiology, route, formulation, dose/units, dosing interval, time scale and observation matrix. Require supported physicochemical data (such as pKa, lipophilicity, solubility, permeability, binding), process-specific clearance/metabolism/transport data and provenance/uncertainty as appropriate to the model. Distinguish in-vitro intrinsic clearance from systemic clearance and binding affinity from a cellular response endpoint. Record observed PK assay matrix, total/unbound status, sampling design and censored measurements.

## Workflow

1. Define the target observable: plasma or tissue, amount or concentration, total or unbound, intracellular or extracellular, parent or metabolite, instantaneous exposure or AUC. Keep every concentration/time/dose unit explicit. Missing binding or tissue information cannot be filled with a default and then described as measured exposure.
2. Choose the simplest defensible structure for the question. A one-compartment check is useful for units and solver behavior, but it is not PBPK. PBPK needs justified species physiology, compartments, blood flows, tissue composition, partitioning and relevant active processes. QSP additionally needs mechanisms, state variables, stoichiometry and observations that can constrain them.
3. Assemble parameter and evidence ledgers with values, units, source assay/conditions, fitted versus fixed status, uncertainty and transformations. Reject booleans/nonfinite/negative physical values, impossible fractions and whitespace identities. Resolve dimension consistency before simulation. For OSPSuite-R, inspect each quantity’s base and display units: the default units passed to functions can differ from those displayed in PK-Sim/MoBi. Explicit conversion helpers return converted values without changing the quantity itself. Use molecular weight and form-specific assumptions explicitly for mass-to-molar conversion.
4. Separate model creation, portable execution and platform capability. The saved PK-Sim CLI manual describes Windows command-prompt usage. The current OSPSuite-R README describes Windows, Ubuntu Linux and Apple Silicon macOS support, and requires R >=4.4 plus rSharp and external dependencies including .NET 10 in this retrieved snapshot. Windows prerequisites include Visual C++ Redistributable; use platform-specific prerequisites. PK-Sim integration has separate requirements. Ubuntu support does not establish compatibility with every Linux distribution. This does not prove native PK-Sim/MoBi GUI support, arbitrary Linux compatibility or availability on a cluster. Verify the exact compatible engine, R/.NET dependencies, platform, license and import/export contracts before any future native run. No OSP software is installed or executed in this collection.
5. Check positivity, conservation/amount balance, solver tolerances, limiting cases and analytic solutions where possible. Carry units into outputs. Distinguish model numerical error from parameter uncertainty. Verify that route/bioavailability and clearance definitions are compatible; a dose/clearance AUC relation requires its stated assumptions.
6. Fit only parameters identifiable from the observed matrix and sampling schedule. Examine parameter correlations, likelihood/profile or suitable uncertainty analyses, prior assumptions and sensitivity. Reserve independent data such as another dose/route/time course for predictive assessment. A plausible curve is not validation; many parameterizations can fit sparse data.
7. Compare exposure and response only after matching free/total status, matrix, time, molecular identity and assay conditions. Total plasma concentration divided by an in-vitro IC50 is not automatically a target-coverage or therapeutic-window estimate. Report alternative assumptions and whether the data constrain the intended conclusion.

## Outputs and checks

Return a model/data readiness record; compartment/equation specification; parameter and unit ledger; simulation and observation tables; numerical/identifiability diagnostics; and exposure interpretation with unresolved requirements. A separately implemented synthetic IV one-compartment amount model with known analytic concentration and AUC can check numerical and unit handling. Record the equations, implementation, tolerances and actual comparison result. This control supplies evidence about that solver and unit conversion; it cannot establish PK-Sim/MoBi behavior, full PBPK, QSP biology or clinical validity.

## Boundaries

Sparse in-vitro potency and ADMET predictions are not sufficient to validate human exposure. Unsupported tissue distributions, unbound fractions, physiological scaling and clinical outcomes must remain unknown. Installation/runtime availability is a separate readiness gate from scientific adequacy. Do not convert this educational workflow into clinical decisions.

## Saved references

- [public source metadata](../../../../citations/by-skill/pbpk-qsp-exposure-interpretation.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/pbpk-qsp-exposure-interpretation.md).
- [public source metadata](../../../../citations/by-skill/pbpk-qsp-exposure-interpretation.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/pbpk-qsp-exposure-interpretation.md).
- [public source metadata](../../../../citations/by-skill/pbpk-qsp-exposure-interpretation.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/pbpk-qsp-exposure-interpretation.md).
- [public source metadata](../../../../citations/by-skill/pbpk-qsp-exposure-interpretation.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/pbpk-qsp-exposure-interpretation.md).
- [public source metadata](../../../../citations/by-skill/pbpk-qsp-exposure-interpretation.md) — inspect receipt and read scope in [public source metadata](../../../../citations/by-skill/pbpk-qsp-exposure-interpretation.md).

Source-derived claims and exact passage locators are in [public source metadata](../../../../citations/by-skill/pbpk-qsp-exposure-interpretation.md). Implementation interpretation is separated in [public source metadata](../../../../citations/by-skill/pbpk-qsp-exposure-interpretation.md). The [execution profile](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/execution/general-execution/scientific-analysis/cellular-system-controls/SKILL.md) documents the limited checks.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/pbpk-qsp-exposure-interpretation.md)
