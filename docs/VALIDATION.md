# Validation

Run the release checks from the repository root with Python 3.10 or later.

```console
python3 scripts/validate_library.py
```

The validator checks stable skill identities, entrypoint digests, workflow membership, catalog and citation references, and local documentation links.

Use the [qualification guide](../QUALIFICATION.md) to interpret the available evidence, and follow the [citations](../citations/README.md) when applying a skill. A workflow on new inputs calls for its own runtime, output, and scientific checks.
