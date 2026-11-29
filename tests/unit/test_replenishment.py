from decimal import Decimal

from enterprise_ai.domain.replenishment.service import calculate_replenishment


def test_calculates_purchase_quantity_and_shortage_warning():
    result = calculate_replenishment(
        stock_on_hand=100,
        daily_demand=10,
        lead_time_days=14,
        safety_stock_days=7,
        unit_cost=Decimal("50"),
        pending_purchase=0,
    )

    assert result.coverage_days == 10
    assert result.target_stock == 210
    assert result.recommended_quantity == 110
    assert result.estimated_cost == Decimal("5500")
    assert result.shortage_before_delivery is True


def test_rejects_negative_inventory_inputs():
    try:
        calculate_replenishment(
            stock_on_hand=-1,
            daily_demand=10,
            lead_time_days=14,
            safety_stock_days=7,
            unit_cost=Decimal("50"),
            pending_purchase=0,
        )
    except ValueError as exc:
        assert "stock_on_hand" in str(exc)
    else:
        raise AssertionError("Expected negative stock to be rejected")
