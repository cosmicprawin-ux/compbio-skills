---
name: enzymeml-model-interoperability
description: "Use when packaging enzyme time-course experiments and mechanistic models for EnzymeML, COPASI, PySCeS or PEtab interoperability."
---

# Enzyme experiment and model interchange

Inventory species, compartments/volumes, reaction stoichiometry, initial concentrations, time units, conditions, observables, uncertainty and measurement IDs. Link each fit to the exact experiment and model revision. Missing identifiers or units block a validated interchange; a plausible object name is not a mapping.

Record the actual schema/package version before writing code. The archived PyEnzyme README illustrates JSON serialization and SBML conversion separately; the legacy v1 API is not interchangeable with v2. A historical EnzymeML publication documents the format lineage, not a guarantee that current methods or constructors match old examples. Consult version-matched schemas and native docs.

Keep kinetic laws and observation/noise models explicit. Verify amount versus concentration, reaction-rate normalization, initial conditions and unit dimensionality. Do not silently use total protein concentration as active-enzyme concentration. A PEtab estimation specification and an SBML simulation model serve different roles and require explicit mappings.

For a real tool round trip, serialize a minimal document, load it in the target version, compare IDs/units/values/stoichiometry/models, simulate common initial conditions, compare observables with tolerances and record any lossy fields. Preserve the original file and native tool logs. Schema validation alone is not biological or numerical equivalence.

Check the actual PyEnzyme release and Python/schema requirements before import or roundtrip. If a compatible implementation is unavailable, provide document-level mapping with that limit instead of claiming execution. Do not modify a shared scientific environment to satisfy an incidental task.

## Evidence and qualification

Read [public source metadata](../../../../citations/by-skill/enzymeml-model-interoperability.md) for captured references and tool-specific limits. Local checks are recorded in the separate execution profile; native numerical controls do not establish model accuracy.

## Bounded task handling

A supplied-file inventory, schema-version review or documentation-level mapping is a valid partial task without an installed target engine. Label untested mappings and missing fields. Claim a successful native round trip only after the matching versions actually load and reproduce the required quantities.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/enzymeml-model-interoperability.md)
