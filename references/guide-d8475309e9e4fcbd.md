# Adapter configuration and release boundaries

For PEFT v0.17.0, consult the versioned official LoRA, checkpoint-format and quantization documentation for initialization, rank/alpha patterns, DoRA/QLoRA, adapter files and k-bit preparation. A later API cannot be assumed available in an older runtime. Inspect actual target-module matches: all-linear targeting can include unintended heads in custom architectures.

Bind base checkpoint, tokenizer/input contract, adapter method/rank/scaling/dropout, target names/shapes, trainable parameters and task head to the export. Check save/reload and any merge under the actual backend, precision and allowed operation. A custom fair-esm LoRA dictionary is not automatically a PEFT-package adapter; shape compatibility alone does not establish identity or restored optimizer/RNG trajectory. No adapter, weights or previous training result is distributed.
