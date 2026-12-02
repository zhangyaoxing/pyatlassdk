"""Generated model for ShardingRecommendationShardCluster. Do not edit manually."""

from __future__ import annotations

from typing import Annotated, Literal
from pyatlassdk.admin._enums import upper_case
from pyatlassdk.admin.models.sharding_recommendation_trigger import ShardingRecommendationTrigger

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardingRecommendationShardCluster(BaseModel):
    """Recommendation to convert the replica set to a sharded cluster."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    triggers: list[ShardingRecommendationTrigger] = Field(description="Monitored conditions that fired and produced this recommendation.")
    type: Annotated[Literal["SHARD_CLUSTER"], BeforeValidator(upper_case)] = Field(description="Recommendation type that produced this recommendation.")
