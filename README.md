# KESTREL — Local Red Team AI

**Status:** Engineering foundation / specification baseline  
**Version:** 0.1.0  
**Runtime:** Local-only after installation  
**Mission:** A research-grade AI security platform for authorized assessments, CTFs, defensive validation, and isolated labs.

KESTREL combines a Core neural model trained from random initialization, a dynamic multi-agent orchestrator, governed tool execution, evidence verification, and auditable reporting.

> This repository begins with architecture, governance, interfaces, and test foundations. It is not yet a functioning autonomous assessment product. No public target may be tested without explicit authorization and a validated scope.

## Approved decisions

- Core model trained from scratch; no pretrained weights as Core initialization.
- Local-only runtime after installation.
- Dynamic agents, not a fixed agent count.
- **Gated autonomy:** independent permitted analysis; human approval before impactful live testing.
- **Adaptive parallelism:** concurrency adapts to task complexity and available resources.
- **Verification:** at least two ordered successful reproductions before a result is classified REPRODUCED. This does not imply absolute certainty or automatically establish impact/severity.
- Reporting: full research log, individual finding reports, and HackerOne drafts. External submission always requires human review.

## Start here

1. [Project Charter](docs/00_PROJECT_CHARTER.md)
2. [System Architecture](docs/01_SYSTEM_ARCHITECTURE.md)
3. [Autonomous Agent Specification](docs/02_AUTONOMOUS_AGENT_SPEC.md)
4. [Security & Authorization](docs/03_SECURITY_AND_AUTHORIZATION.md)
5. [Core Model & Training](docs/04_CORE_MODEL_AND_TRAINING.md)
6. [Engineering Handoff](docs/08_ENGINEERING_HANDOFF.md)
7. [Acceptance Criteria](docs/09_ACCEPTANCE_CRITERIA.md)

## Maturity

Specification and repository foundation only. Implementation, integration, and acceptance testing remain outstanding.
