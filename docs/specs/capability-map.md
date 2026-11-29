# Capability Map: Enterprise AI Operations Platform

This map defines stable capability boundaries for the modular monolith.

| Capability | Responsibility | Depends on | Initial delivery |
|---|---|---|---|
| `inventory-replenishment` | Calculate coverage, target stock, shortage risk, and purchase recommendation | — | MVP |
| `approval-policy` | Apply human approval thresholds and required roles | `inventory-replenishment` | MVP |
| `agent-orchestration` | Interpret requests, select tools, and explain results | `inventory-replenishment`, `approval-policy` | Planned |
| `enterprise-adapters` | Connect persistence, REST, LLM providers, and MCP | Domain/application ports | Planned |
| `evaluation-observability` | Evaluate outputs and capture traces and metrics | Agent/adapters | Planned |
| `platform-deployment` | Package and deploy with Docker, Kubernetes, Terraform, ECS, and EKS | Application runtime | Planned |

## Build order

`inventory-replenishment` → `approval-policy` → `agent-orchestration` → `enterprise-adapters` → `evaluation-observability` → `platform-deployment`

LLMs may interpret and orchestrate requests, but they must not own business calculations or approval rules.
