"""Generated model for ShardingInsightsBalancingWindow. Do not edit manually."""

from __future__ import annotations

from typing import Annotated, Literal
from pyatlassdk.admin._enums import upper_case

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardingInsightsBalancingWindow(BaseModel):
    """Balancing window configured on the sharded cluster. When configured, the balancer moves data only during the daily interval between `startTime` and `endTime`."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    end_time: str | None = Field(default=None, alias="endTime", description="Time of day at which the balancing window ends, in 24-hour `HH:MM` format as configured on the cluster. Present only when `status` is `CONFIGURED`.")
    start_time: str | None = Field(default=None, alias="startTime", description="Time of day at which the balancing window starts, in 24-hour `HH:MM` format as configured on the cluster. Present only when `status` is `CONFIGURED`.")
    status: Annotated[Literal["CONFIGURED", "NOT_CONFIGURED", "FAILED_TO_DETERMINE", "FAILED_INITIAL_METRIC_PENDING"], BeforeValidator(upper_case)] = Field(description="State of the balancing window. `CONFIGURED` means the cluster restricts balancing to the interval between `startTime` and `endTime`. `NOT_CONFIGURED` means the balancer may run at any time. `FAILED_INITIAL_METRIC_PENDING` means MongoDB Cloud has not yet collected balancer metrics for a recently created or converted cluster. `FAILED_TO_DETERMINE` means the window could not be resolved.")
