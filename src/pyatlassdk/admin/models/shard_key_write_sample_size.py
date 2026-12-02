"""Generated model for ShardKeyWriteSampleSize. Do not edit manually."""

from __future__ import annotations

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardKeyWriteSampleSize(BaseModel):
    """Number of sampled write operations that MongoDB Cloud used to compute the write distribution, broken down by the command that issued them."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    delete: int | None = Field(default=None, description="Number of sampled `delete` operations.")
    find_and_modify: int | None = Field(default=None, alias="findAndModify", description="Number of sampled `findAndModify` operations.")
    total: int | None = Field(default=None, description="Total number of sampled write operations.")
    update: int | None = Field(default=None, description="Number of sampled `update` operations.")
