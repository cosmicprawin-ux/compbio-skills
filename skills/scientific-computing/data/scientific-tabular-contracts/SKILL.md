---
name: scientific-tabular-contracts
description: "Use for scientific CSV/record joins and exports with stable identifiers and typed values."
---

## Table procedure

Declare row grain, exact identity keys, column types/units, null/censoring vocabulary and expected join cardinality before parsing. Preserve original values and every explicit normalization. Reject missing/duplicate keys when uniqueness is required, invalid finite-number conversions and silent row loss. Reopen the saved table and compare identities, values, types, relations, units and count changes.

A CSV coercion or syntactically valid table is not a scientific acceptance decision.

## Release-sensitive applicability review (2026-11-29)

For a pandas3 port, check the new inferred string dtype and Copy-on-Write behavior against the actual import/export contract. Declare identifier dtypes and missing-value rules explicitly, preserve leading zeros and distinguish missing labels from the literal text 'nan'.

Chained assignment can fail to update the original table under Copy-on-Write; use an explicit supported assignment path and verify the serialized result. Keep the original pure helper's tested scope and older validated pandas profiles; a current release does not retrospectively qualify either implementation.

Sources: [official source 1](https://pandas.pydata.org/docs/whatsnew/v3.0.0.html) · [official source 2](https://api.github.com/repos/pandas-dev/pandas/releases/tags/v3.0.0) · [official source 3](https://api.github.com/repos/pandas-dev/pandas/releases/tags/v3.1.1)

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/scientific-tabular-contracts.md)
