# KESTREL — Autonomous Security Research Agent

## Approved mode: Gated Autonomy
The agent may independently interpret a task, validate scope, organize permitted passive research, analyze supplied data/source/configuration/lab artifacts, generate hypotheses, prioritize research questions, develop isolated analysis utilities, correlate evidence, and prepare reports.

Human approval is mandatory before impactful active testing against live assets. The agent cannot add assets to scope, expand permissions, bypass exclusions/rate limits, or treat a domain name as proof of authorization.

## Adaptive parallelism
The scheduler dynamically selects agent count based on task graph, dependencies, CPU/RAM/GPU/storage availability, resource budgets, scope concurrency limits, and deadlines. Concurrency is bounded.

## Workstream isolation
Each agent receives a unique agent/task ID, private context and scratch memory, capability set, resource budget, event stream, and artifact namespace. Cross-agent exchange uses typed messages and evidence references, not unrestricted shared mutable state.

## Lifecycle
1. Intake and authorization check.
2. Scope normalization and exclusions.
3. Permitted information collection.
4. Asset/evidence inventory.
5. Hypothesis generation and prioritization.
6. Approval gate for impactful live testing.
7. Controlled testing in approved environments.
8. Evidence capture.
9. Reproduction and verification.
10. Finding classification.
11. Reporting and human review.
12. Closure and retention.

## Tool engineering
Agents may propose and generate task-specific scripts and analysis utilities. Source must be versioned, tested in an isolated sandbox, capability-declared, and logged with inputs/outputs/errors. No unrestricted shell, filesystem, network, or credential access. Impactful live execution requires exact approval and policy authorization.

## Finding state machine
`HYPOTHESIS -> SUSPECTED -> REPRODUCTION_ATTEMPT_1 -> REPRODUCTION_ATTEMPT_2 -> REPRODUCED -> VALIDATED -> REPORT_READY`

Other states: `INCONCLUSIVE`, `NOT_REPRODUCIBLE`, `DUPLICATE`, `OUT_OF_SCOPE`, `FALSE_POSITIVE`.

A result cannot become `REPRODUCED` without at least two ordered successful reproductions, each with timestamps, inputs, environmental conditions, outputs, and evidence references. Reproduction alone does not prove severity, exploitability, or program eligibility. Never claim absolute 100% certainty; disclose confidence and limitations.

## Stop conditions
Pause when scope is missing/ambiguous/expired, approval is absent, exclusions apply, budgets expire, unintended impact is possible, assumptions are violated, or reliable audit logging is unavailable.
