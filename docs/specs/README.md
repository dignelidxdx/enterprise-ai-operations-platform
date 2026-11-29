# Project Specifications

This directory is the source of truth for the current product and architecture scope.

- [Capability map](capability-map.md): stable boundaries and build order.
- [Functional specification](functional-spec.md): user behavior, rules, and acceptance criteria.
- [Technical specification](technical-spec.md): architecture, interfaces, testing, and deployment constraints.

## Spec-driven workflow

1. Update the relevant specification before changing behavior.
2. Define or update acceptance criteria.
3. Implement the smallest vertical slice.
4. Add or update tests.
5. Run the suite locally and in Docker.
6. Update the README and specifications when supported behavior changes.

The specifications are living documents and must evolve with the system.
