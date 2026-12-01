---
name: gromacs-continuation
description: "Check whether a GROMACS checkpoint belongs to the producing TPR and whether its original outputs can be appended. Use for local GROMACS restart, length-only extensions, missing or mismatched checkpoints, conflicting append files, and Amber or NAMD files supplied as GROMACS inputs."
---

## GROMACS continuation procedure

1. Bind producing TPR, checkpoint and the exact output files named by the checkpoint to a trusted manifest. Check that the requested checkpoint exists before launch; an absent -cpi can allow a new start. Amber and NAMD artifacts have different engine roles.
2. Preserve the original TPR if its target is sufficient. For a length-only extension, use the installed compatible gmx convert-tpr -extend with the extension in ps. A physical-setting change is a separate review.
3. Choose append or an intentional numbered separate part explicitly. For append, copy the complete original output set to a new authorized working directory; inspect checkpoint-named filenames, offsets and checksums. A conflicting append set does not invalidate an intentional -noappend review. Do not rename/delete files to bypass checksum protection.
4. Use explicit -cpi and matching output-prefix arguments in an authorized mdrun. Preserve preflight status separately from execution. Afterward, read the starting/final checkpoint steps and time and verify the intended target. For append, verify the unchanged original byte prefix up to each checkpoint offset. Report exact command/build and omitted checks. Process completion alone does not prove resumption.

[Usage and qualification](../../../../USAGE.md) · [Sources and attribution](../../../../citations/by-skill/gromacs-continuation.md)
