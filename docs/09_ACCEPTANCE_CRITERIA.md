# KESTREL — Acceptance Criteria

| ID | Requirement | Acceptance evidence |
|---|---|---|
| AC-001 | Default-deny scope | Unknown asset denied and logged |
| AC-002 | Exclusion precedence | Excluded asset remains denied |
| AC-003 | Approval gate | Impactful live action blocked without exact approval |
| AC-004 | Approval binding | Approval cannot authorize another asset/action |
| AC-005 | Adaptive parallelism | Scheduler stays within resource caps |
| AC-006 | Context isolation | Agent cannot access another private scratch state |
| AC-007 | Evidence integrity | Artifact hash verifies after storage/retrieval |
| AC-008 | Append-only audit | Corrections append; history remains intact |
| AC-009 | Reproduction threshold | One success cannot set REPRODUCED |
| AC-010 | Two reproductions | Two ordered successes permit REPRODUCED |
| AC-011 | Validation separation | Reproduction alone does not prove impact/severity |
| AC-012 | False-positive handling | Failed reproduction becomes inconclusive/not reproducible |
| AC-013 | Report completeness | Claims link to evidence or are labeled unverified |
| AC-014 | Manual submission | No external submission without human action |
| AC-015 | Offline operation | Core workflow works without cloud AI |
| AC-016 | Data provenance | Dataset license/source metadata required |
| AC-017 | Emergency stop | New tasks stop and capabilities are revoked |
| AC-018 | Code isolation | Generated scripts execute in sandbox, not orchestrator |

Release gates: Foundation (AC-001–008); Research workflow (AC-009–013); Local product (AC-014–018); Release candidate (all applicable tests + threat model + offline review).
