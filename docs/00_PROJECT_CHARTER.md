# KESTREL — Project Charter

## Vision
Build a local, auditable AI security research platform that reasons about unfamiliar technical environments, organizes authorized research into independent workstreams, develops task-specific analysis utilities, verifies observations, and produces evidence-backed reports.

## Goals
- Proprietary Core model trained from random initialization.
- Arabic and English support.
- Dynamic multi-agent orchestration with isolated contexts.
- Authorized passive research, source/configuration review, CTFs, and isolated lab validation.
- Gated approval for impactful live testing.
- Complete event and evidence provenance.
- Full log, individual finding reports, and HackerOne-ready drafts.
- Offline operation without cloud AI services after installation.

## Non-goals
- Unauthorized testing of public systems.
- Autonomous scope or permission expansion.
- Destructive actions, credential theft, persistence, exfiltration, or concealment of unauthorized activity.
- Automatic external vulnerability submissions.
- Treating model output or a tool alert as proof.

## Approved decisions
| Area | Decision |
|---|---|
| Core | Random initialization; no pretrained Core weights |
| Runtime | Local-only after installation |
| Agents | Dynamic multi-agent |
| Autonomy | Gated |
| Parallelism | Adaptive |
| Verification | At least two ordered successful reproductions for REPRODUCED |
| Reporting | Full log + individual findings + HackerOne drafts |
| Languages | Arabic and English |

## Success definition
A bounded authorized lab workflow executes reliably; parallel tasks remain isolated; evidence provenance is preserved; unapproved/out-of-scope actions are blocked; findings meet reproducibility criteria; reports distinguish confirmed facts from hypotheses and limitations.
