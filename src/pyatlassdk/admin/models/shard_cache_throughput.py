"""Generated model for ShardCacheThroughput. Do not edit manually."""

from __future__ import annotations

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardCacheThroughput(BaseModel):
    """Bytes per second that the shard moved in and out of the cache over the last hour."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    read_into_bytes_per_second: float = Field(alias="readIntoBytesPerSecond", description="Average bytes per second read into the cache, across the shard's nodes over the last hour.")
    written_from_bytes_per_second: float = Field(alias="writtenFromBytesPerSecond", description="Average bytes per second written from the cache, across the shard's nodes over the last hour.")
