"""Generated model for ShardKeyAnalysisRequest. Do not edit manually."""

from __future__ import annotations

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardKeyAnalysisRequest(BaseModel):
    """Shard key to analyze for one collection."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    include_key_characteristics: bool | None = Field(default=None, alias="includeKeyCharacteristics", description="Flag that indicates whether to return the cardinality, frequency and monotonicity of the candidate shard key.")
    include_read_write_distribution: bool | None = Field(default=None, alias="includeReadWriteDistribution", description="Flag that indicates whether to return how reads and writes would be routed across shards under the candidate shard key. This requires query sampling to have collected operations for the namespace.")
    namespace: str = Field(description="Combination of the database and collection to analyze, written as `<database>.<collection>`.")
    shard_key: list[dict[str, str]] = Field(alias="shardKey", description="Candidate shard key, given as one object per shard key field in the order the fields form the key. Field order is significant: `[{\"a\": \"1\"}, {\"b\": \"1\"}]` and `[{\"b\": \"1\"}, {\"a\": \"1\"}]` are different shard keys. At most one field may be `hashed`.")
