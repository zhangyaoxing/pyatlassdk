"""Generated model for ShardMeasurementDataPoint. Do not edit manually."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardMeasurementDataPoint(BaseModel):
    """Value of one measurement at one moment in time. The `value` is `null` when no reading exists for that moment."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    timestamp: datetime = Field(description="Date and time of the data point. This parameter expresses its value in the ISO 8601 timestamp format in UTC.")
    value: float | None = Field(description="Value of the measurement at this moment, in the `units` of the measurement. `null` when no reading exists for this moment, including the period after a cluster or shard is created before MongoDB Cloud starts collecting its metrics.")
