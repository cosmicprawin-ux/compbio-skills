# Contributing to CompBio Skills

Link the skill ID and describe the scientific decision, input contract, or failure case your change addresses. Include the source edition and a public locator when a claim depends on a paper, manual, or software API.

1. Update the existing `SKILL.md` when its responsibility already matches the change. Keep its stable ID and use related workflow maps for additional paths to it.
2. State applicable assumptions, required inputs, output evidence, and failure conditions. Contribute portable execution procedures and site profiles to the [CompBio Agent skill library](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/README.md).
3. Add or update public citation metadata and the affected qualification records. Identify copied or adapted material and include any required source attribution and notice before distributing it.
4. Refresh the entry digest in `catalog.json` and corresponding indexes when an entry or its path changes. Recheck affected documentation links and workflow branches.
5. Run `python3 scripts/validate_library.py`. Describe any numerical, runtime, or application checks separately, with their scope and limits.

Use public or synthetic examples. Keep source files, credentials, account details, and private project artifacts out of contributions.
