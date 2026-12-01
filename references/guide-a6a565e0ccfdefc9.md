<!-- Authored procedural guidance; cited sources retain their own rights. -->

# Source-located decisions

Paraphrased adaptations for the named skill. Only the listed source passages were inspected; no universal thresholds or reproduced engine performance are claimed.

## sc-m1

**Evidence class:** paper-supported scientific decision; local workflow implementation is an adaptation

**Trigger:** Designing a multichain sequence or preserving motifs/symmetry

**Action:** Declare designed/fixed chains, residue-index mapping and tied-position groups before decoding; verify lengths, fixed identities and tied groups on each actual output sequence.

**Assumptions:** Backbone coordinates/masks and residue numbering are fixed and the selected checkpoint supports the intended mode.

**Diagnostic:** Emit per-chain sequence-to-residue map plus fixed/tied constraint audit.

**Failure:** Fixed motifs are mapped by concatenated-string offsets or tied residues drift independently.

**Interpretation limit:** Architecture supports conditional sequence generation; this does not validate binder specificity, active-site chemistry or ligand-conditioned design.

## sc-m2

**Evidence class:** paper-supported scientific decision; local workflow implementation is an adaptation

**Trigger:** Ranking designed sequences or reporting success

**Action:** Keep conditional likelihood, native recovery, predicted refolding and experimental structural/function/developability evidence as distinct outcome levels. Record checkpoint noise variant and sampling temperature when comparing recoveries.

**Assumptions:** Evaluation uses the intended backbone/task and independently specified criteria.

**Diagnostic:** Separate constraint validity, sequence diversity, structure-prediction agreement and measured outcomes.

**Failure:** High recovery or self-consistency is labeled successful folding, stability or function.

**Interpretation limit:** Backbone noise and inference temperature alter recovery; published experimental successes do not validate a new sequence or universal design-score threshold.

