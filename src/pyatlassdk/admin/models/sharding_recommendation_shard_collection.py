"""Generated model for ShardingRecommendationShardCollection. Do not edit manually."""

from __future__ import annotations

from typing import Annotated, Literal
from pyatlassdk.admin._enums import upper_case
from pyatlassdk.admin.models.sharding_recommendation_trigger import ShardingRecommendationTrigger

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardingRecommendationShardCollection(BaseModel):
    """Recommendation to shard one collection."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    triggers: list[ShardingRecommendationTrigger] = Field(description="Monitored conditions that fired and produced this recommendation.")
    type: Annotated[Literal["SHARD_COLLECTION"], BeforeValidator(upper_case)] = Field(description="Recommendation type that produced this recommendation.")
    namespace: str = Field(description="Namespace of the collection to shard, in `<database>.<collection>` form.")
