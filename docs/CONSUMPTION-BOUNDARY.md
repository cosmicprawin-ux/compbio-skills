# Consuming CompBio Skills

A consumer reads a pinned scientific library release or a managed read-only copy. Schema-1 [catalog.json](../catalog.json) connects 372 stable scientific IDs to relative file paths, SHA-256 digests, and evidence qualifications. [Workflow routes](../navigation/workflows.json) reference those IDs and link to optional execution handoffs in CompBio Agent.

CompBio Skills supplies scientific guidance. Consumers supply the model, installed scientific software, state, output storage, authorization, and validation. [CompBio Agent](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/docs/skills.md) owns general execution procedures and optional site profiles in a separately pinned catalog. Load only the procedures relevant to the task.

Bind actual inputs, units, versions, and acceptance checks to each proposed operation. Preserve evidence of what ran and what was verified. See [library usage](../USAGE.md) and [qualification](../QUALIFICATION.md).
