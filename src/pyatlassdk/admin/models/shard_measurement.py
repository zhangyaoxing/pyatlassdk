"""Generated model for ShardMeasurement. Do not edit manually."""

from __future__ import annotations

from typing import Annotated, Literal
from pyatlassdk.admin._enums import upper_case
from pyatlassdk.admin.models.shard_measurement_data_point import ShardMeasurementDataPoint

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardMeasurement(BaseModel):
    """Time series of one measurement on one shard of the cluster."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    data_points: list[ShardMeasurementDataPoint] = Field(alias="dataPoints", description="Data points of the measurement at `granularity` intervals, starting at `start` and not passing `end`, in ascending time order.")
    name: Annotated[Literal["SYSTEM_CPU", "SYSTEM_MEMORY", "SYSTEM_NETWORK", "DISK_IOPS", "DISK_LATENCY", "DISK_THROUGHPUT", "DISK_SPACE", "CONNECTIONS", "OPCOUNTERS", "QUEUES", "REPLICATION_LAG"], BeforeValidator(upper_case)] = Field(description="Measurement that the data points quantify.")
    replica_set_name: str = Field(alias="replicaSetName", description="Human-readable label that identifies the shard, as the replica set name of its members.")
    units: Annotated[Literal["BYTES", "BYTES_PER_SECOND", "GIGABYTES", "GIGABYTES_PER_HOUR", "MEGABYTES_PER_SECOND", "MICROSECONDS", "MILLISECONDS", "PERCENT", "SCALAR", "SCALAR_PER_SECOND"], BeforeValidator(upper_case)] = Field(description="Unit in which the data points express the measurement.")
