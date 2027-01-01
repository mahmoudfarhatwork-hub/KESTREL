# KESTREL — Data & Knowledge Architecture

## Layers
- PostgreSQL: structured assessments, tasks, agents, scopes, findings, approvals, and events.
- pgvector: semantic retrieval where useful.
- Local artifact store: evidence, generated code, datasets, and checkpoints.
- Optional graph store: only after a demonstrated need and measured value.

## Provenance
Every knowledge item records source, source URI/origin, license, collection/publication date, language, topic, content hash, verification state, validity period where relevant, and dataset split.

## Source quality
Prefer primary vendor advisories, standards bodies, official vulnerability records, maintainer documentation, and original research. Community sources are leads, not automatic ground truth.

## Retrieval safety
Retrieved content is untrusted. It cannot change policy, grant authorization, modify capabilities, or override approval gates.
