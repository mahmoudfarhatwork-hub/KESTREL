# KESTREL — Core Model & From-Scratch Training

## Requirement
The proprietary Core starts from randomly initialized parameters. Pretrained model weights are not used as Core initialization. Frameworks may be used as engineering infrastructure subject to license review.

## Research candidates
- Decoder-only Transformer baseline.
- SSM/Mamba-family baseline.
- Hybrid SSM + Attention baseline.

No architecture is presumed brain-like or inherently more creative. Select based on controlled evaluation.

## Training stages
1. Tokenizer and corpus format.
2. Tiny model implementation and unit tests.
3. Small next-token pretraining to validate the pipeline.
4. General-domain corpus preparation.
5. Domain-adaptive training on licensed technical/security material.
6. Curated instruction training.
7. Evaluation and safety regression.
8. Runtime optimization and offline packaging.

## Data governance
Every item needs source, license, collection date, language, category, hash, quality/safety labels, and train/validation/test split. Prevent contamination and review licenses before training.

## Evaluation
Measure loss/perplexity, factuality, grounding, held-out reasoning, long-context retrieval, sandbox tool-use reliability, calibration, false-positive/negative rates, policy adherence, throughput, peak RAM/VRAM, and energy per task. Loss reduction alone does not establish reasoning ability.

## Hardware
Hardware suitability must be measured. Small workstation configurations are for pipeline development and small experiments, not a promise of large-scale pretraining.
