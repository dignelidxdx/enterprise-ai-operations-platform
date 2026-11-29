from dataclasses import dataclass
from decimal import Decimal

from enterprise_ai.domain.replenishment.service import (
    ReplenishmentResult,
    calculate_replenishment,
)


@dataclass(frozen=True)
class ApprovalDecision:
    required: bool
    role: str


def recommend_replenishment(
    *,
    stock_on_hand: int,
    daily_demand: int,
    lead_time_days: int,
    safety_stock_days: int,
    unit_cost: Decimal,
    pending_purchase: int,
) -> tuple[ReplenishmentResult, ApprovalDecision]:
    result = calculate_replenishment(
        stock_on_hand=stock_on_hand,
        daily_demand=daily_demand,
        lead_time_days=lead_time_days,
        safety_stock_days=safety_stock_days,
        unit_cost=unit_cost,
        pending_purchase=pending_purchase,
    )
    if result.estimated_cost > Decimal("20000"):
        role = "manager_and_finance"
    elif result.estimated_cost > Decimal("10000"):
        role = "purchasing"
    else:
        role = "manager"
    return result, ApprovalDecision(required=True, role=role)
