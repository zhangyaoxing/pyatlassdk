"""Generated model for ShardKeyMostCommonValue. Do not edit manually."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardKeyMostCommonValue(BaseModel):
    """Shard key value that occurs frequently in the sampled documents, with the number of sampled documents that carry it."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    frequency: int | None = Field(default=None, description="Number of sampled documents that carry this shard key value.")
    truncated: bool | None = Field(default=None, description="Flag that indicates whether MongoDB Cloud omitted `value` because it was too large to return. When this flag is `true`, `frequency` still describes a real shard key value even though the value itself is absent.")
    value: dict[str, dict[str, Any]] | None = Field(default=None, description="Shard key value, given as one field-value pair per shard key field. This parameter is absent when `truncated` is `true`.")
