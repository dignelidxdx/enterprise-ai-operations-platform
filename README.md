# Enterprise AI Operations Platform

An extensible enterprise AI operations platform for intelligent inventory management, agentic decision support, human-in-the-loop approvals, evaluation, observability, and production-oriented integrations.

This repository is a practical Forward Deployed AI Engineering lab. It starts with a deterministic inventory replenishment vertical slice and grows toward a production-oriented platform without hiding business rules inside an LLM.

## Project status

The MVP includes Python 3.12+, FastAPI, domain-driven hexagonal architecture, deterministic replenishment calculations, human approval thresholds, simulated data, Pytest coverage, Docker Compose, and deployment placeholders for Kubernetes and Terraform.

## What the MVP does

For product A, with 100 units in stock, daily demand of 10, a 14-day lead time, 7 safety-stock days, USD 50 unit cost, and no pending purchase, the API returns 10 days of coverage, target stock of 210, a recommendation for 110 units costing USD 5,500, a shortage-before-delivery warning, and mandatory manager approval.

## Documentation

- [Capability map](docs/specs/capability-map.md)
- [Functional specification](docs/specs/functional-spec.md)
- [Technical specification](docs/specs/technical-spec.md)
- [Specification workflow](docs/specs/README.md)

## Architecture

- `domain/`: business rules with no infrastructure dependencies.
- `application/`: use cases and approval policies.
- `adapters/`: HTTP, persistence, LLM, REST, and MCP boundaries.
- `bootstrap/`: FastAPI composition root.
- `tests/`: unit and API contract tests.
- `deploy/`: Kubernetes and Terraform structure.

The intended agent flow is: `user request → agent interpretation → programmatic tool call → deterministic use case → explanation + human approval`.

The first implementation is stateless and local. PostgreSQL, MongoDB, REST, LLM, MCP, RAG, Bedrock, Langfuse, ECS, and EKS/Helm are future adapters or deployment stages.

## Quick start with Python

Requires Python 3.12 or newer. Run `python -m venv .venv`, activate it with `.\.venv\Scripts\Activate.ps1`, install with `python -m pip install -e ".[dev]"`, run `pytest`, and start with `uvicorn enterprise_ai.bootstrap.app:app --reload`.

Open <http://localhost:8000/docs> for interactive OpenAPI documentation.

## Quick start with Docker

Requires Docker Desktop with the Linux engine running. Run `docker compose up --build`.

The API is available at <http://localhost:8000>, health at <http://localhost:8000/health>, and documentation at <http://localhost:8000/docs>.

Run tests inside the image with `docker compose run --rm api pytest`. Stop with `docker compose down`.

## API example

Use `POST /api/v1/inventory/replenishment/recommendation` with JSON containing `product_id`, `stock_on_hand`, `daily_demand`, `lead_time_days`, `safety_stock_days`, `unit_cost`, and `pending_purchase`.

## Development workflow

1. Read or update the relevant specification in `docs/specs/`.
2. Add an acceptance test before changing behavior.
3. Implement the smallest vertical slice.
4. Run `pytest` locally or `docker compose run --rm api pytest`.
5. Update the README and specifications when behavior changes.

Business calculations must remain deterministic and independent from the LLM. The LLM may interpret requests, choose tools, and explain results, but it must not own inventory formulas or approval policy.

## Infrastructure roadmap

1. Python local runtime.
2. Docker image and Compose.
3. Kubernetes base manifests and local overlays.
4. Terraform modules and environments.
5. AWS ECS or EKS/Helm deployment.

Reference repositories:

- [kubernetes-task-api](https://github.com/dignelidxdx/kubernetes-task-api)
- [event-driven-data-platform-lab](https://github.com/dignelidxdx/event-driven-data-platform-lab)

They are reference material only; this project will adopt patterns gradually and keep the MVP understandable.

## Safety and scope

The MVP does not create purchase orders, automatically approve purchases, write to an ERP, call a production LLM, deploy cloud infrastructure, or modify external services. Those actions require explicit authorization and additional specifications.

## License

See [LICENSE](LICENSE).
