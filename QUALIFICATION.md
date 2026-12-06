# Skill qualification

Use the skill instructions and their cited sources to judge whether a method fits the inputs, software version, and scientific question. The [source-linked review index](citations/refinement-review.json) records selected published method and implementation references. The [catalog](catalog.json) records each skill ID, layer, file digest, and evidence scope.

## Read evidence at the right level

| Evidence | What it establishes |
| --- | --- |
| Source and contract review | The method, API, file format, or written procedure has been checked against documentation appropriate to the skill. |
| Numerical or artifact check | A named calculation, input identity, or output property has been checked for the stated context. |
| Native execution | The actual software, versions, inputs, and outputs were observed for the specific operation. |
| Scientific interpretation | The result satisfies the acceptance criteria and assumptions for the question and data. |

A new use should check the relevant layers separately. See [validation](docs/VALIDATION.md) for the release checks available from this checkout.

<a id="scientific"></a>

## Scientific methods

Start with the [scientific index](skills/README.md) and use the skill's assumptions, cited sources, and acceptance criteria when evaluating a result.

## Execution handoffs

General execution and site qualification belong to [CompBio Agent](https://github.com/cosmicprawin-ux/compbio-agent/blob/main/skills/QUALIFICATION.md). Scientific acceptance remains a separate check against the methods and sources here.
