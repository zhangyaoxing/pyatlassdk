"""Generated model for SkuServiceResponse. Do not edit manually."""

from __future__ import annotations

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class SkuServiceResponse(BaseModel):
    """Generated model for SkuServiceResponse."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    name: str | None = Field(default=None, description="Human-readable name of the SKU service as shown on invoices.")
