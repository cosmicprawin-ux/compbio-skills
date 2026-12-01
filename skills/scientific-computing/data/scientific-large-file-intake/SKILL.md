---
name: scientific-large-file-intake
description: "Use when a large trajectory, numeric archive or collection needs bounded inspection before analysis."
---

# Inspect large scientific files without bulk copying

## Decision procedure

Inspect path, size, modification metadata and format/header first; estimate atom/record count, frame selection and working memory. Select a compatible reader that can slice or stream without loading the full file. Avoid creating a local mirror simply to discover file roles.

Bind selected coordinates/records to source metadata, indexes, topology/schema and hashes of the consumed subset. A subset hash identifies those bytes, not the entire file. Preserve the source unchanged and report what was actually read.

For NetCDF inspect variable rank: a restart time can be scalar while a trajectory time is an array. Retain precision, units and cell conventions.

## Required output

Produce a decision receipt containing input identities, settings/transformations, accepted and rejected artifacts, metric/units, evidence links and an explicit scope or missing prerequisite.

## Evidence and sources

- [https://docs.scipy.org/doc/scipy/reference/generated/scipy.io.netcdf_file.html](https://docs.scipy.org/doc/scipy/reference/generated/scipy.io.netcdf_file.html)

Source instructions, data, model weights and scientific evidence retain their own rights and validation boundaries.

Return inspected metadata and selected ranges/records with reader, topology/schema, units/precision and subset identity. The 18.7 GB archive's four selected-frame readback is bounded evidence; it does not certify every frame or make the subset digest a full-file checksum.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/scientific-large-file-intake.md)
