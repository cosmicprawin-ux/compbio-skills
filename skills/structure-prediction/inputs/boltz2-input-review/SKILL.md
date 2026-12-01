---
name: boltz2-input-review
description: "Check a Boltz-2 YAML input against the intended protein sequence, chain IDs, ligand or ion inventory, and alignment provenance."
---

# Review Boltz-2 inputs

1. Confirm the YAML format and release, then match the exact protein sequence and each distinct chain or component ID to the input receipt. For repeated entities, check both unique IDs and the intended number of copies.
2. Compare the CCD or SMILES representation with the approved compound identity. Review which components are present for each state. Carry the coordinate reference and preparation decisions separately from the YAML.
3. Review the declared MSA mode and template chain provenance against the installed release documentation. Keep structural input review scoped to the requested output. Save the reviewed YAML digest, component inventory, and any unresolved inputs.

## Related execution and review

[Full model workflow](../../predictors/boltz2-prediction-workflow/SKILL.md) records environment, preprocessing, execution, output and evidence boundaries beyond this input check.

## Additional decision checks

- For broader input chemistry/stoichiometry and output pairing, read [public source metadata](../../../../citations/by-skill/boltz2-input-review.md). Bind input constructs, copies, ligand states and ions to actual output components using tool-specific chain/token/atom mappings.

Return YAML digest and per-state component inventory with multiplicities, chemical identity and declared MSA mode. Verify required ions/cofactors and state changes explicitly. Empty-MSA or single-seed settings define information supplied, not universal accuracy.

## Release-sensitive decision checks

For contact/pocket conditioning, record whether it is a soft input or an enforced potential, the native residue/atom indexing and the actual code release. The v2.2.0 notes (2025-07-15) report repairs to contact/pocket conditioning; a successfully parsed older YAML is insufficient evidence that its requested conditioning acted. Preserve that older result and check condition satisfaction before reusing it as a constrained result.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/boltz2-input-review.md)
