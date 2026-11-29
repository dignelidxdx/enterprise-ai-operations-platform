from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class ReplenishmentResult:
    coverage_days: int
    target_stock: int
    recommended_quantity: int
    estimated_cost: Decimal
    shortage_before_delivery: bool


def calculate_replenishment(
    *,
    stock_on_hand: int,
    daily_demand: int,
    lead_time_days: int,
    safety_stock_days: int,
    unit_cost: Decimal,
    pending_purchase: int,
) -> ReplenishmentResult:
    values = {
        "stock_on_hand": stock_on_hand,
        "daily_demand": daily_demand,
        "lead_time_days": lead_time_days,
        "safety_stock_days": safety_stock_days,
        "pending_purchase": pending_purchase,
    }
    for name, value in values.items():
        if value < 0:
            raise ValueError(f"{name} cannot be negative")
    if unit_cost < 0:
        raise ValueError("unit_cost cannot be negative")
    if daily_demand == 0:
        return ReplenishmentResult(
            coverage_days=0,
            target_stock=0,
            recommended_quantity=0,
            estimated_cost=Decimal("0"),
            shortage_before_delivery=False,
        )

    coverage_days = stock_on_hand // daily_demand
    target_stock = daily_demand * (lead_time_days + safety_stock_days)
    available_at_delivery = stock_on_hand + pending_purchase
    recommended_quantity = max(0, target_stock - available_at_delivery)
    shortage_before_delivery = stock_on_hand < daily_demand * lead_time_days

    return ReplenishmentResult(
        coverage_days=coverage_days,
        target_stock=target_stock,
        recommended_quantity=recommended_quantity,
        estimated_cost=unit_cost * recommended_quantity,
        shortage_before_delivery=shortage_before_delivery,
    )
