# KESTREL — Engineering Handoff

## Implementation order
1. Repository, CI, lint/type checks, versioning.
2. Domain model and database migrations.
3. Scope manifest parser and default-deny Policy Gateway.
4. Append-only event ledger and artifact hashing.
5. Emergency stop and approval-bound capabilities.
6. Orchestrator, adaptive scheduler, isolated agent runtime.
7. Core model research tracks and reproducible training/evaluation.
8. Verification state machine and evidence correlation.
9. Reporting engine and desktop UI.
10. Authorized lab adapters, offline packaging, hardening.

## Workstreams
- WS1 Repository & developer experience.
- WS2 Domain model, persistence, migrations.
- WS3 Scope and policy enforcement.
- WS4 Orchestration and agent isolation.
- WS5 Evidence, audit, and verification.
- WS6 Core model research.
- WS7 UI and reporting.

## Engineering rules
- Every feature has acceptance tests.
- Review dependency licenses and maintenance.
- Never commit secrets or private evidence.
- Policy enforcement must remain outside model-generated logic.
- Agents invoke tools only through registered adapters.
- No target-specific test before scope and approval checks.
- Store timestamps in UTC; localize only in the UI.
- Document failures, denials, retries, and cancellation.

## Definition of Done
Implementation complete; unit/integration/security/policy tests pass; logs and failure modes covered; docs updated; offline behavior verified; no acceptance criterion silently waived.
