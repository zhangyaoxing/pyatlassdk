"""Generated model for ShardMetricsResponse. Do not edit manually."""

from __future__ import annotations

from typing import Annotated, Literal
from pyatlassdk.admin._enums import upper_case
from pyatlassdk.admin.models.shard_alert import ShardAlert
from pyatlassdk.admin.models.shard_cache_throughput import ShardCacheThroughput
from pyatlassdk.admin.models.shard_cpu_utilization import ShardCpuUtilization
from pyatlassdk.admin.models.shard_operations import ShardOperations

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardMetricsResponse(BaseModel):
    """Metrics for one shard of a sharded cluster, covering its size, its load, and any alerts open on its nodes."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    alerts: list[ShardAlert] | None = Field(default=None, description="Alerts open on this shard's nodes, sorted by creation date with the most recently created first. MongoDB Cloud returns this property when you request a single shard, and returns at most 100 alerts.")
    cache_throughput: ShardCacheThroughput | None = Field(default=None, alias="cacheThroughput")
    cpu_utilization: ShardCpuUtilization = Field(alias="cpuUtilization")
    data_size_bytes: int = Field(alias="dataSizeBytes", description="Total size of the user data stored on this shard. The resource expresses this value in bytes.")
    range_deleter_tasks: float | None = Field(default=None, alias="rangeDeleterTasks", description="Average number of range deletion tasks queued across the shard's nodes, measured at the time of the request.")
    read_latency_microseconds: float | None = Field(default=None, alias="readLatencyMicroseconds", description="Average latency of the read operations this shard served over the last hour, in microseconds.")
    read_operations_per_second: ShardOperations = Field(alias="readOperationsPerSecond")
    replica_set_name: str = Field(alias="replicaSetName", description="Name of the shard's replica set. This is the name that identifies the same shard on the processes, alerts, events, and backup resources.")
    sharded_collections: int = Field(alias="shardedCollections", description="Number of sharded collections with data on this shard.")
    warnings: list[Annotated[Literal["HOTSPOT"], BeforeValidator(upper_case)]] = Field(description="Conditions that MongoDB Cloud observed on this shard relative to the rest of the cluster. `HOTSPOT` means this shard's average CPU utilization is more than twice the average across all shards of the cluster. This is a cluster-scoped comparison, so its value depends on how loaded the other shards are and not only on this shard.")
    write_operations_per_second: ShardOperations = Field(alias="writeOperationsPerSecond")
