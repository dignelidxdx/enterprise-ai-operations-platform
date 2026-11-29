# Technical Specification: Enterprise AI Operations Platform MVP

## Architecture

The MVP is a modular monolith using Hexagonal Architecture and domain-driven design. The domain layer owns business rules and has no dependency on FastAPI, databases, Docker, or LLM providers. The application layer coordinates use cases. Inbound adapters expose HTTP endpoints. Outbound adapter packages reserve ports for persistence, LLMs, REST integrations, and MCP.

The composition root is `src/enterprise_ai/bootstrap/app.py`. The first persistence implementation is intentionally omitted because the initial scenario uses request data and simulated fixtures.

## Technology constraints

- Python 3.12 or newer.
- FastAPI for HTTP.
- Pydantic v2 for API validation.
- Pytest for unit and API tests.
- Docker Compose for local execution.
- Decimal for currency calculations.
- No runtime LLM dependency in the MVP.

## Project structure

- `src/enterprise_ai/domain/`: pure business rules.
- `src/enterprise_ai/application/`: use cases and policies.
- `src/enterprise_ai/adapters/`: inbound and outbound integration boundaries.
- `src/enterprise_ai/bootstrap/`: application composition root.
- `tests/unit/`: deterministic domain tests.
- `tests/api/`: HTTP contract tests.
- `data/simulated/`: versioned sample enterprise data.
- `docs/specs/`: functional, technical, and capability specifications.
- `deploy/kubernetes/`: Kubernetes bases and overlays.
- `deploy/terraform/`: reusable modules and environment roots.

## Data flow

`HTTP request → FastAPI adapter → application use case → domain service → result and approval decision → HTTP response`

Future agent flow:

`User request → agent interpretation → programmatic tool call → deterministic use case → explanation and approval request`

## API contract

`POST /api/v1/inventory/replenishment/recommendation`

```json
{
  "product_id": "product-a",
  "stock_on_hand": 100,
  "daily_demand": 10,
  "lead_time_days": 14,
  "safety_stock_days": 7,
  "unit_cost": "50",
  "pending_purchase": 0
}
```

The response includes coverage, target stock, recommended quantity, estimated cost, shortage risk, and approval data.

## Testing strategy

- Unit tests prove domain calculations and validation.
- API tests prove HTTP status codes and response contracts.
- Future contract tests will prove PostgreSQL, MongoDB, REST, LLM, and MCP adapters.
- Future evaluation datasets will test tool selection, parameter extraction, explanation quality, and approval compliance.

## Deployment strategy

1. Python virtual environment.
2. Docker image and Compose service.
3. Kubernetes base manifests and local overlays.
4. Terraform modules and environment configuration.
5. AWS ECS or EKS/Helm deployment.

Terraform apply, cloud deployment, image pushes, and external-service changes require explicit authorization.

## Design decisions

- Keep business logic independent from the LLM.
- Keep the first runtime stateless and local.
- Add infrastructure as adapters and deployment layers.
- Prefer simple vertical slices over speculative platform components.
- Treat specifications and tests as the source of truth for behavior.
