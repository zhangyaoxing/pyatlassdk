"""Generated model for ShardingRecommendationsResponse. Do not edit manually."""

from __future__ import annotations

from pyatlassdk.admin.models.sharding_recommendation import ShardingRecommendation

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardingRecommendationsResponse(BaseModel):
    """Sharding recommendations generated for one cluster."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    recommendations: list[ShardingRecommendation] = Field(description="Sharding recommendations for the cluster. Each recommendation identifies the recommendation type that produced it in its `type` property.")
