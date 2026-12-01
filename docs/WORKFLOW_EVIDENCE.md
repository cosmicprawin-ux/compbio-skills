# Workflow verification examples

Papers, software manuals, and experience with computational workflows informed the checks below. Apply them to the inputs, outputs, and evidence available for your task.

| Workflow | What to verify |
| --- | --- |
| MD staging and continuation | Verify the engine, step and time ranges, checkpoint identity, and parts of a trajectory before calling a run a continuation. Pair the [MD stage and restart route](../WORKFLOWS.md#md-stage-or-restart) with the applicable [Palmetto result handoff](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/sites/palmetto/sites/results/palmetto-result-handoff/SKILL.md). |
| Free-energy and reweighting review | Recomputed saved results can establish arithmetic and unit consistency for the archived inputs. Estimator support, early versus late agreement, and scientific acceptance require their own checks. See [free-energy auditing](../WORKFLOWS.md#audit-free-energy-data). |
| Structural selection and docking | Bind coordinates to the selected structure and receptor frame. Inspect pose alignment and chemical identity separately from return status or rank. See [docking evidence](../WORKFLOWS.md#review-docking-artifacts). |
| Protein-model artifacts | Record sequence identity, windows, pooling, grouping, and cache conventions before comparing saved representations or results. See [protein-model representations](../WORKFLOWS.md#extract-protein-model-features). |

Record scheduler state, artifact identity, and scientific interpretation in separate fields. Apply the method's acceptance criteria to the results you can verify.
