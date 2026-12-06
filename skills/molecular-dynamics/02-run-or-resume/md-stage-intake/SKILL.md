---
name: md-stage-intake
description: "Identify the MD engine and exact workflow stage from requested behavior, output artifacts and producing-run provenance."
---

# Route a molecular dynamics request to its stage

1. Identify whether the requested deliverable is a prepared input set, minimized coordinates, equilibrated state, production segment, continued segment or analysis. A filename alone cannot establish the state or engine.
2. Match the artifacts to the engine and producing receipt. Amber commonly uses a prmtop and inpcrd or rst7. GROMACS uses a topology/include tree and a TPR and CPT at run time. A NAMD PSF-based workflow uses matching PSF/PDB plus binary coordinates or velocities and an XSC when periodic. Some supported interoperability workflows intentionally reuse a different engine's file format.
   Confirm the declared engine and provenance.
3. Route to the matching engine and stage skill. Keep topology identity, atom order, previous state, periodic cell, desired settings and validated runtime with the handoff. Ask only for the missing field that prevents a decision.
4. Separate input review from scientific execution. When reporting an existing stage, require an engine log and readable artifact evidence.

Synthesis of guarded archive handoff and engine-specific file-role checks; not a new engine execution.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/md-stage-intake.md)
