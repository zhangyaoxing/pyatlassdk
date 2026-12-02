"""Generated model for ShardCpuUtilization. Do not edit manually."""

from __future__ import annotations

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardCpuUtilization(BaseModel):
    """CPU utilization of the shard's nodes over the last hour, as a percentage."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    average_percent: float = Field(alias="averagePercent", description="Average CPU utilization across the shard's nodes over the last hour.")
    maximum_percent: float = Field(alias="maximumPercent", description="Highest CPU utilization that any one of the shard's nodes reached over the last hour.")
