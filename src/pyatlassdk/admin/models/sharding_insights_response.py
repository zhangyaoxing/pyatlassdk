"""Generated model for ShardingInsightsResponse. Do not edit manually."""

from __future__ import annotations

from typing import Annotated, Literal
from pyatlassdk.admin._enums import upper_case
from pyatlassdk.admin.models.sharding_insights_balancing_window import ShardingInsightsBalancingWindow

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardingInsightsResponse(BaseModel):
    """Cluster-level sharding state of one sharded cluster: shard count, balancer state, config server availability, and the configured balancing window."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    balancer_state: Annotated[Literal["BALANCING", "IDLE", "DISABLED", "FAILED_TO_DETERMINE"], BeforeValidator(upper_case)] = Field(alias="balancerState", description="State of the cluster balancer. `BALANCING` means a balancer round is in progress. `IDLE` means the balancer is enabled and no round is in progress. `DISABLED` means the balancer is turned off. `FAILED_TO_DETERMINE` means the balancer state could not be resolved.")
    balancing_window: ShardingInsightsBalancingWindow = Field(alias="balancingWindow")
    config_server_status: Annotated[Literal["AVAILABLE", "UNAVAILABLE", "FAILED_TO_DETERMINE"], BeforeValidator(upper_case)] = Field(alias="configServerStatus", description="Availability of the cluster's config servers. `AVAILABLE` means at least one config server reported recently. `UNAVAILABLE` means config servers exist but none has reported recently. `FAILED_TO_DETERMINE` means availability could not be resolved.")
    total_shards: int = Field(alias="totalShards", description="Number of shards in the cluster.")
