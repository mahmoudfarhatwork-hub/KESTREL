# KESTREL — Security & Authorization

## Authorization manifest
Each assessment must specify owner, authorization reference, exact targets, allowed activity categories, exclusions, validity window, rate/concurrency limits, data restrictions, approval checkpoints, and emergency-stop process.

A company name or domain alone is never authorization.

## Default deny
Unknown assets are denied. Discovered subdomains, redirects, linked services, third-party services, and cloud-hosted assets do not inherit authorization automatically. Exclusions override broad allow rules. Expired authorization stops target-specific activity.

## Approval gate
Before impactful live action, present exact asset, action category, expected risk/impact, authorization clause, rate/time constraints, and stop/rollback plan. Approval applies only to the exact action and asset.

## Data protection
Minimize collection; redact credentials, tokens, personal data, and unrelated customer data; encrypt sensitive local artifacts; apply access controls and retention rules; never commit secrets.

## Isolation
Run generated code in disposable resource-limited sandboxes. Separate orchestrator and tool workers. Restrict mounts and network access. Use non-root execution. Treat retrieved content and model-generated code as untrusted.

## Emergency stop
Stop new tasks, cancel queued work, safely terminate workers, revoke short-lived capabilities, preserve evidence/logs, and record the trigger.

## Threat model
Prompt injection, poisoned knowledge, agent privilege escalation, cross-task leakage, compromised adapters, artifact tampering, scope confusion, false findings, and unsafe updates.
