"""Generated model for QuerySamplingResponse. Do not edit manually."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class QuerySamplingResponse(BaseModel):
    """Query sampling state for one namespace of one cluster. Sampled queries feed the shard key analysis for the namespace."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    active: bool = Field(description="Flag that indicates whether query sampling is observably running on the namespace. May still be `false` in the response to a successful create request; it becomes `true` asynchronously once the cluster applies the sampling configuration.")
    namespace: str = Field(description="Human-readable label that identifies the namespace (`<database>.<collection>`) on which queries are sampled.")
    sampled_reads_bytes: int | None = Field(default=None, alias="sampledReadsBytes", description="Total size in bytes of the read operations sampled on the namespace.")
    sampled_reads_count: int | None = Field(default=None, alias="sampledReadsCount", description="Number of read operations sampled on the namespace.")
    sampled_writes_bytes: int | None = Field(default=None, alias="sampledWritesBytes", description="Total size in bytes of the write operations sampled on the namespace.")
    sampled_writes_count: int | None = Field(default=None, alias="sampledWritesCount", description="Number of write operations sampled on the namespace.")
    samples_per_second: float | None = Field(default=None, alias="samplesPerSecond", description="Maximum number of queries sampled per second on the namespace. MongoDB Cloud sets this rate.")
    start_time: datetime | None = Field(default=None, alias="startTime", description="Date and time when query sampling started on the namespace. This parameter expresses its value in the ISO 8601 timestamp format in UTC.")
