"""Generated model for ShardKeyReadSampleSize. Do not edit manually."""

from __future__ import annotations

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardKeyReadSampleSize(BaseModel):
    """Number of sampled read operations that MongoDB Cloud used to compute the read distribution, broken down by the command that issued them."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    aggregate: int | None = Field(default=None, description="Number of sampled `aggregate` operations.")
    count: int | None = Field(default=None, description="Number of sampled `count` operations.")
    distinct: int | None = Field(default=None, description="Number of sampled `distinct` operations.")
    find: int | None = Field(default=None, description="Number of sampled `find` operations.")
    total: int | None = Field(default=None, description="Total number of sampled read operations.")
