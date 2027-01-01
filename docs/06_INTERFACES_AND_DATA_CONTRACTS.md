# KESTREL — Interfaces & Data Contracts

## Logical services
project_service, scope_service, policy_service, orchestrator, agent_runtime, model_gateway, knowledge_service, tool_registry, sandbox_manager, evidence_service, verification_service, reporting_service, audit_service.

## API rules
Local API by default; typed requests/responses; authenticated local identities; idempotency for state changes; versioned endpoints; structured errors; no policy bypass endpoints.

## Core entities
Project, Assessment, ScopeManifest, Approval, Task, AgentInstance, ToolDefinition, ToolExecution, Event, Artifact, Observation, Finding, Reproduction, Report.

## Event contract
Each event includes event_id, UTC timestamp, assessment/task/agent IDs, event type, action, status, artifact references, tool/code versions, parent event, integrity hash, and metadata.

## Finding contract
Each finding includes finding_id, assessment_id, asset_id, title, classification, reproduction_count, ordered reproduction records, evidence IDs, impact assessment, severity, confidence, limitations, scope status, and timestamps.

These are initial contracts. Implementation must add strict JSON Schema validation, enums, and database constraints.
