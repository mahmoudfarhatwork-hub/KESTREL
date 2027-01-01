# KESTREL — System Architecture

```text
Desktop UI
   |
Local Application API
   |
Policy & Scope Gateway <--- Authorization / Scope Registry
   |
Task Orchestrator
   |
Adaptive Agent Scheduler
   |--------------------|--------------------|
Core Model          Knowledge Services    Governed Tool Adapters
   |--------------------|--------------------|
Evidence & Append-only Event Ledger
   |
Verification Engine
   |
Reporting Engine
```

## Subsystems
1. **Core Model:** research and compare random-init Transformer, SSM/Mamba-family, and Hybrid SSM+Attention candidates. Architecture choice must be benchmark-driven.
2. **Orchestrator:** task decomposition, dependency graph, dynamic agent lifecycle, budgets, deadlines, cancellation.
3. **Agent Runtime:** unique identity, bounded context, explicit capabilities, isolated scratch memory, resource/time budget, audit trail.
4. **Policy Gateway:** default-deny scope validation, exclusions, expiry, rate/concurrency limits, exact approval-bound capabilities.
5. **Knowledge:** PostgreSQL for structured records; pgvector for semantic retrieval; local artifact store for evidence, datasets, and checkpoints. Retrieval never grants authorization.
6. **Tool Governance:** registered adapters only; generated scripts sandboxed and reviewed before execution; no arbitrary shell access from prompts.
7. **Evidence Ledger:** append-only event semantics, UTC timestamps, hashes, parent/child event links, raw outputs retained separately from interpretations.
8. **Verification:** separate hypotheses, observations, reproductions, and validated findings.
9. **Reporting:** complete timeline, per-finding reports, human-reviewed submission drafts.

## Invariants
- Scope validation precedes target-specific actions.
- Every action maps to an assessment, task, agent, authorization context, and event.
- Every finding references evidence.
- Generated tools have version and provenance.
- Model-generated outputs are untrusted until verified.
- No state promotion without explicit transition criteria.

## Core architecture research
Benchmark Transformer, SSM/Mamba-family, and Hybrid candidates on the same tasks and hardware. Compare quality, long-context behavior, retrieval, throughput, memory, energy per task, and training stability. Do not assume SSM is a biological brain model or inherently more creative.
