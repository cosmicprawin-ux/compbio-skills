---
name: extract-sabio-reaction-models
description: "Extract reaction, rate-law, parameter, species, units and assay context from supplied SABIO-RK records or SBML/EnzymeML exports, distinguishing current access documentation from legacy interfaces."
---

# Extract SABIO reaction models

Read [public source metadata](../../../../citations/by-skill/extract-sabio-reaction-models.md) (C06–C08). The update titled “SABIO-RK in 2027” was published 5 November 2026. It describes reaction-centred entries pairing parameters with laws, participants and experimental conditions. Its September 2026 counts are a dated publication snapshot. Do not treat them as a live count or a count of independent observations.

For supplied records, preserve database entry ID and revision, publication DOI, assay locator, reaction equation and direction, reversibility, reactant/product/modifier roles, enzyme identity/variant/source, rate-law name and explicit equation, parameter-to-species binding and units, experimental pH/temperature/buffer and fixed/varied concentrations. A Km with no associated species in a multi-substrate reaction is unresolved. Preserve rate-law symbols and namespace/identifier mappings; never substitute a generic irreversible equation.

For XML, resolve namespaces and retain MathML, local versus global parameter scope and unit definitions. Do not execute formulas from records. Preserve a missing reversibility flag as unknown. Do not assume every XML export is SBML or every EnzymeML version uses the same serialization; identify its declared schema/version and use version-matched documentation. Carry raw time-course data references, fit model and estimated parameters as separate objects when present. A separately selected XML reader must preserve those semantics; no parser is bundled.

The original 2026 paper, section “New web services”, documents a public REST API without registration, an OpenAPI specification, paginated JSON/CSV/SBML/EnzymeML outputs and a limit of 60 requests/minute/client. These are paper-version interface descriptions, not a successful current endpoint or schema test. The earlier UI capture was a JavaScript shell and its export landing returned404; preserve those access failures separately. Before implementing a client, inspect the actual version-matched schema and current terms. The paper’s “Data availability” describes internal non-commercial research/academic use, which is distinct from unrestricted redistribution or a live rights check. [Original methods](https://doi.org/10.1093/nar/gkag1118).

Return a model extraction record with equations/units/roles intact, a missing-information list and separate format/access evidence. Reconcile database-derived models to the source paper before reuse; imported models may encode fitted assumptions rather than directly measured constants.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/extract-sabio-reaction-models.md)
