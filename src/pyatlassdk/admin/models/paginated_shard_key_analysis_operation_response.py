"""Generated model for PaginatedShardKeyAnalysisOperationResponse. Do not edit manually."""

from __future__ import annotations

from pyatlassdk.admin.models.link import Link
from pyatlassdk.admin.models.shard_key_analysis_operation_response import ShardKeyAnalysisOperationResponse

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class PaginatedShardKeyAnalysisOperationResponse(BaseModel):
    """Generated model for PaginatedShardKeyAnalysisOperationResponse."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    links: list[Link] | None = Field(default=None, description="List of one or more Uniform Resource Locators (URLs) that point to API sub-resources, related API resources, or both. RFC 5988 outlines these relationships.")
    results: list[ShardKeyAnalysisOperationResponse] = Field(description="List of returned documents that MongoDB Cloud provides when completing this request.")
    total_count: int | None = Field(default=None, alias="totalCount", description="Total number of documents available. When `includeCount` is set to `false`, MongoDB Cloud may omit this value or return it when the count is available without additional calculation. The total number is an estimate and may not be exact.")
