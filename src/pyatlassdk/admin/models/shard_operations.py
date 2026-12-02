"""Generated model for ShardOperations. Do not edit manually."""

from __future__ import annotations

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardOperations(BaseModel):
    """Operations per second that the shard served over the last hour."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    average: float = Field(description="Average operations per second across the shard's nodes over the last hour.")
    maximum: float = Field(description="Highest operations per second that any one of the shard's nodes reached over the last hour.")
