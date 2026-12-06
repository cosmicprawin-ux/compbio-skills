---
name: glycan-connectivity-curation
description: "Map deposited glycans to polymer attachment sites and verify branch definitions, atom-level glycosidic bonds and export completeness."
---

# Curate deposited glycan connectivity

1. Start with the full remediated PDBx/mmCIF deposition. Resolve glycan entity definition, branch index, glycan asym instance and polymer attachment. Preserve label and author identifiers, alternate conformers and insertion codes.
2. Branched glycans are not polymer sequences: their atom_site.label_seq_id can be null. Join branch-list numbering through the glycan instance mapping rather than treating label_seq_id as a sugar index. Use explicit branch-link definitions and instance-level connection records to reconstruct the glycan graph. Confirm the root attachment and each internal link against actual coordinate atoms.
   Apply symmetry where required. Keep unattached sugars and unsupported connections explicit.
3. Check any derived export for missing sugars, roots, attachment atoms or internal links. Preserve original link and identity metadata in the review. Motif patterns, reagent names, and complete glycans in solution require separate evidence.
4. Report observed graph completeness and any unresolved coordinate or annotation gaps by glycan instance.

[wwPDB carbohydrate remediation](https://www.wwpdb.org/documentation/carbohydrate-remediation)

## Applicable decision details

Carry the deposited branch/root and atom-level connectivity through source-to-export mapping before choosing simulation templates or patches. A complete observed glycan graph does not establish complete biological glycosylation, solution composition or available force-field coverage.

Keep a missing coordinate sugar/link distinguishable from an absent annotation and report parameter support separately when a simulation handoff is requested.

1LFG two modeled glycan instances/five sugars/three internal links/two attachments and missing-sugar control; no complete solution glycoform or simulation-parameter claim.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/glycan-connectivity-curation.md)
