# Learning paths

Each path links to the same skills used by the main catalog. Start with supplied artifacts or a small public example, describe your expected evidence, and use the linked checks before interpreting the result.

| Path | Start here | Practice task | Evidence to capture |
| --- | --- | --- | --- |
| Molecular dynamics | [MD task index](../MD_TASK_INDEX.md) | Given a topology, a trajectory, and a log, identify the run stage and check whether the files describe the same attempt. | Input identity, units, observable definitions, and values verified from the files. |
| Free-energy analysis | [Audit free-energy data](../WORKFLOWS.md#audit-free-energy-data) | Use a small published or synthetic case to explain when the chosen estimator applies and what weak support does to interpretation. | Units and sign conventions, sampling assumptions, and any overlap or convergence checks supported by the data. |
| Structure and sequence | [Choose or review a structure prediction](../WORKFLOWS.md#predict-or-review-structure) | Map a public protein sequence or structure record to its chains and residues. Explain what confidence values can support. | Public accession, chain and residue mapping, model version, confidence representation, and ambiguities. |
| Transcriptomics | [Bulk RNA-seq handoff](../WORKFLOWS.md#bulk-rnaseq-handoff) or [single-cell count review](../WORKFLOWS.md#single-cell-input-and-representation) | Trace a documented count matrix to sample identities and sketch a comparison. | Count scale, independent sample unit, technical grouping, design, and missing inputs. |

For a paper-based exercise, start with [scientific evidence review](../WORKFLOWS.md#review-existing-evidence). Record source locators next to the claims they support, and keep the interpretation tied to the experiment or implementation described.

Practice operating the assistant, managing run evidence, or following site policy with the [Agent execution skills](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/README.md).
