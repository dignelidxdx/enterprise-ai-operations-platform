# Functional Specification: Inventory Replenishment MVP

## Objective

Build a local-first enterprise operations service that helps an inventory manager decide how many units of a product should be purchased before inventory runs out.

## Primary scenario

The user provides current stock, daily demand, supplier lead time, safety-stock policy, unit cost, and pending purchases. The service returns a recommendation, shortage risk, estimated cost, and required human approval role.

| Input | Value |
|---|---:|
| Stock on hand | 100 units |
| Daily demand | 10 units |
| Lead time | 14 days |
| Safety stock | 7 days |
| Unit cost | USD 50 |
| Pending purchase | 0 units |

Expected result: 10 days of coverage, target stock of 210 units, recommendation of 110 units, cost of USD 5,500, and a shortage warning before delivery.

## Functional requirements

- **FR-001:** Calculate coverage as `stock_on_hand // daily_demand` when demand is greater than zero.
- **FR-002:** Calculate target stock as `daily_demand * (lead_time_days + safety_stock_days)`.
- **FR-003:** Subtract stock on hand and pending purchases from target stock; never recommend a negative quantity.
- **FR-004:** Calculate cost with decimal currency arithmetic.
- **FR-005:** Warn when stock on hand is lower than demand during supplier lead time.
- **FR-006:** Require human approval for every recommendation.
- **FR-007:** Expose `GET /health`, `POST /api/v1/inventory/replenishment/recommendation`, and `/docs`.
- **FR-008:** Reject empty product identifiers and negative numeric inputs.

## Approval policy

- Up to and including USD 10,000: manager approval.
- Above USD 10,000: purchasing approval.
- Above USD 20,000: manager, purchasing, and finance approval.

## Non-functional requirements

- Run locally with Python 3.12+ and Docker Compose.
- Keep calculations deterministic and independent from an LLM.
- Do not execute approvals automatically.
- Require no cloud account, credential, or external service for the MVP.
- Use a modular-monolith structure suitable for later deployment.

## Acceptance criteria

- The initial scenario returns 110 units and USD 5,500.
- The initial scenario reports a shortage before delivery.
- The initial scenario requires manager approval.
- Unit and API tests pass in Python and in the Docker image.
- A new developer can start the API using the README commands.

## Out of scope

Purchase-order creation, automatic approvals, ERP writes, authentication, real database persistence, production LLM calls, MCP, RAG, Bedrock, Langfuse, Terraform apply, ECS, and EKS deployment.
