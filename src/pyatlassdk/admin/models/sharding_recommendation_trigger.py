"""Generated model for ShardingRecommendationTrigger. Do not edit manually."""

from __future__ import annotations

from typing import Annotated, Literal
from pyatlassdk.admin._enums import upper_case

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardingRecommendationTrigger(BaseModel):
    """One monitored condition that fired, observed on one entity."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    name: str = Field(description="Identifier of the monitored condition that fired.")
    target: str | None = Field(default=None, description="Entity the condition was observed on: a namespace in `<database>.<collection>` form, a host name, or a replica set (shard) name, as identified by `targetType`. Present if and only if `targetType` is present; both are absent for cluster-wide conditions, such as `UNSHARDED_COLLECTION_COUNT`, which are not tied to a single entity. The cluster is already identified in the request path.")
    target_type: Annotated[Literal["REPLICA_SET", "HOST", "NAMESPACE"], BeforeValidator(upper_case)] | None = Field(default=None, alias="targetType", description="Kind of entity that `target` identifies. Present if and only if `target` is present; both are absent for cluster-wide conditions.")
    unit: Annotated[Literal["BYTES", "PERCENT", "SCALAR", "MICROSECONDS"], BeforeValidator(upper_case)] = Field(description="Unit of the measured trigger value.")
    value: float | None = Field(default=None, description="Measured value of the trigger metric for this entity. This parameter is absent when no finite measurement was available.")
