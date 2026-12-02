"""Generated model for ShardMeasurementsResponse. Do not edit manually."""

from __future__ import annotations

from typing import Annotated, Literal
from datetime import datetime
from pyatlassdk.admin._enums import upper_case
from pyatlassdk.admin.models.shard_measurement_series import ShardMeasurementSeries

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardMeasurementsResponse(BaseModel):
    """Measurement time series of one shard over the requested window."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    cluster_name: str = Field(alias="clusterName", description="Human-readable label that identifies the cluster.")
    end: datetime = Field(description="Date and time at which the window ends. This parameter expresses its value in the ISO 8601 timestamp format in UTC.")
    granularity: Annotated[Literal["PT30S", "PT1M", "PT3M", "PT15M", "PT1H", "PT3H"], BeforeValidator(upper_case)] = Field(description="Interval between consecutive data points, in ISO 8601 duration format. Either the requested `granularity` or, when none was requested, the resolution MongoDB Cloud chose for the width of the window.")
    group_id: str = Field(alias="groupId", description="Unique 24-hexadecimal digit string that identifies the project.")
    measurements: list[ShardMeasurementSeries] = Field(description="One time series per requested measurement, in the order of the measurement names. A measurement MongoDB Cloud has no readings for is still listed, with `null` data point values.")
    replica_set_name: str = Field(alias="replicaSetName", description="Human-readable label that identifies the shard, as the replica set name of its members.")
    start: datetime = Field(description="Date and time of the first data point. This parameter expresses its value in the ISO 8601 timestamp format in UTC.")
