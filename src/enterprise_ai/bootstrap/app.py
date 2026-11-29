from decimal import Decimal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from enterprise_ai.application.replenishment import recommend_replenishment

app = FastAPI(
    title="Enterprise AI Operations Platform",
    version="0.1.0",
    description="Decision support for enterprise inventory operations.",
)


class ReplenishmentRequest(BaseModel):
    product_id: str = Field(min_length=1)
    stock_on_hand: int = Field(ge=0)
    daily_demand: int = Field(ge=0)
    lead_time_days: int = Field(ge=0)
    safety_stock_days: int = Field(ge=0)
    unit_cost: Decimal = Field(ge=0)
    pending_purchase: int = Field(default=0, ge=0)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/v1/inventory/replenishment/recommendation")
def replenishment_recommendation(request: ReplenishmentRequest) -> dict:
    try:
        result, approval = recommend_replenishment(
            stock_on_hand=request.stock_on_hand,
            daily_demand=request.daily_demand,
            lead_time_days=request.lead_time_days,
            safety_stock_days=request.safety_stock_days,
            unit_cost=request.unit_cost,
            pending_purchase=request.pending_purchase,
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    return {
        "product_id": request.product_id,
        "coverage_days": result.coverage_days,
        "target_stock": result.target_stock,
        "recommended_quantity": result.recommended_quantity,
        "estimated_cost": str(result.estimated_cost),
        "shortage_before_delivery": result.shortage_before_delivery,
        "approval": {"required": approval.required, "role": approval.role},
    }
