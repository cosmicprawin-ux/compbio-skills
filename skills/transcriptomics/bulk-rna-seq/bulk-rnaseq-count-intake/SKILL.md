---
name: bulk-rnaseq-count-intake
description: "Validate raw and estimated bulk RNA-seq count matrices, sample identity and biological replication before differential-expression modeling."
---

1. Preserve the supplied matrix and metadata. Identify which columns are gene identifiers, lengths, annotations and actual samples. Never count a length column as a sample. Reject blank/unknown IDs, duplicate gene/sample IDs, booleans, NaN/infinity, negative values and shape mismatches. Document whether technical partitions were summed and by what verified library identity.
2. Join metadata to matrix columns by an exact unique sample key. Reorder metadata after proving set equality; never rely on row position. Distinguish donor/animal, fraction, biological sample, library and run. Repeated fractions and technical libraries do not create additional independent animals. Obtain a defensible pair/repeated-measure mapping before fitting subject effects.
3. Raw read-assignment counts must be nonnegative integers for this intake path. Reject TPM, CPM, FPKM and log/transformed tables for raw-count modeling. Do not round normalized values into counts. Fractional estimated counts are a different supported route: record the quantifier, transcript reference, tx2gene coverage/collisions, importer version and countsFromAbundance policy.
4. For tximport, record counts/abundance/length separately. For full-transcript bulk data, with original estimated counts (countsFromAbundance="no"), use the documented downstream offset/import recipe; lengthScaledTPM/scaledTPM count construction must not also receive the length offset. These are supported library-scaled constructed counts, not permission to pass an arbitrary TPM matrix.
   For 3′-tagged assays whose counts lack full-transcript length bias, use the documented original-count route without a full-transcript length offset or countsFromAbundance length scaling; pin the assay before choosing the route. Verify the chosen downstream method/version; the local guard tests the intake contract, not tximport execution.
5. Flag all-zero genes; reject zero-count libraries. Filter low expression using the declared design and method, retaining the exclusion mask and tested universe. Require real biological replication for inferential claims; technical duplication is insufficient. Unknown pairing, batch or representation remains a gate.

The public GSE60450 case contains 12 fraction libraries from two mice per stage across three stages. Exact cross-fraction animal pairing is not established here. Its six basal libraries form the scoped native contrast; the separate toy quantification illustrative case is not that cohort.

Return the sample-keyed matrix/metadata and explicit count-state/offset handoff, with exclusions and remaining independent biological units. The public 12-library fraction example is not 12 independent animals; unknown cross-fraction pairing remains unknown. Valid fractional estimated-count imports stay available through their documented quantifier/importer route.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/bulk-rnaseq-count-intake.md)
