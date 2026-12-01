<!-- Authored procedural guidance; cited sources retain their own rights. -->

# PoET-2 reference

## Architecture and objective

Retrieval-augmented hierarchical encoder with causal and masked decoders and optional structure conditioning.

## Training sources

The paper describes family-centric sequence modeling and optional structural inputs. Preserve its released data and prompt construction details with the exact checkpoint.

## Checkpoint parameters

The upstream release and its checkpoint config define the model capacity and decoder interfaces.

## Inputs and applications

Homolog-family context, sequence variants and optional WT/homolog structures with stable identifiers. Conditional embeddings, substitutions/indels, inverse-folding queries and controllable sequence proposals.

## Limits and current evidence

The upstream environment uses a customized FlashAttention component. It requires an isolated compatible runtime. Official source, current paper and interface documentation were collected; native runtime validation is pending.

[Primary project](https://github.com/OpenProteinAI/PoET-2).
