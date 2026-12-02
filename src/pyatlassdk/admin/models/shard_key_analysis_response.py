"""Generated model for ShardKeyAnalysisResponse. Do not edit manually."""

from __future__ import annotations

from typing import Annotated, Literal
from datetime import datetime
from pyatlassdk.admin._enums import upper_case
from pyatlassdk.admin.models.shard_key_most_common_value import ShardKeyMostCommonValue
from pyatlassdk.admin.models.shard_key_read_sample_size import ShardKeyReadSampleSize
from pyatlassdk.admin.models.shard_key_write_sample_size import ShardKeyWriteSampleSize

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardKeyAnalysisResponse(BaseModel):
    """Completed analysis of one candidate shard key, describing how well the key would distribute the collection's documents and operations across shards."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    avg_doc_size_bytes: int | None = Field(default=None, alias="avgDocSizeBytes", description="Average size of one document in the collection, in bytes.")
    correlation_coefficient: float | None = Field(default=None, alias="correlationCoefficient", description="Correlation between the candidate shard key and the order in which documents were inserted, from `-1` to `1`. Values near `1` or `-1` indicate a monotonically changing key, which directs all inserts to one shard. This parameter is absent when the shard key has no supporting index or the collection is clustered, in which case MongoDB Cloud does not compute it.")
    created_at: datetime = Field(alias="createdAt", description="Date and time when this shard key analysis was requested (ISO 8601 format in UTC). This is when the analysis was submitted, not when it completed; the completion time is the `updatedAt` of the operation that produced it.")
    expires_at: datetime = Field(alias="expiresAt", description="Date and time when MongoDB Cloud stops returning this shard key analysis (ISO 8601 format in UTC). Reads after this time return an HTTP 404 status.")
    id: str = Field(description="Unique 24-hexadecimal digit string that identifies this shard key analysis. This is the same identifier as the `operationId` of the operation that produced it.")
    is_unique: bool | None = Field(default=None, alias="isUnique", description="Flag that indicates whether the index supporting the candidate shard key enforces a uniqueness constraint.")
    monotonicity: Annotated[Literal["MONOTONIC", "NOT_MONOTONIC", "UNKNOWN"], BeforeValidator(upper_case)] | None = Field(default=None, description="Whether the shard key value increases or decreases with the order in which documents were inserted. A monotonically changing shard key directs all inserts to one shard. `UNKNOWN` indicates that MongoDB Cloud could not determine monotonicity, which happens when the shard key has no supporting index or the collection is clustered.")
    most_common_values: list[ShardKeyMostCommonValue] | None = Field(default=None, alias="mostCommonValues", description="Shard key values that occur most frequently in the sampled documents, with how often each occurs. MongoDB Cloud returns this parameter only to callers that can read the collection's data, because it carries values out of the collection rather than statistics about them.")
    namespace: str = Field(description="Combination of the database and collection that was analyzed, written as `<database>.<collection>`.")
    note: str | None = Field(default=None, description="Guidance from MongoDB on how to interpret the metrics in this analysis. This parameter is absent when the analysis carries no guidance.")
    num_distinct_values: int | None = Field(default=None, alias="numDistinctValues", description="Number of distinct values that the candidate shard key takes across the sampled documents. A value close to `numDocsSampled` indicates high cardinality, which distributes documents well.")
    num_docs_sampled: int | None = Field(default=None, alias="numDocsSampled", description="Number of documents that MongoDB Cloud sampled to compute these metrics.")
    num_docs_total: int | None = Field(default=None, alias="numDocsTotal", description="Number of documents in the collection.")
    num_orphan_docs: int | None = Field(default=None, alias="numOrphanDocs", description="Number of orphaned documents in the collection. This parameter is absent for collections that have none.")
    percentage_of_multi_shard_reads: float | None = Field(default=None, alias="percentageOfMultiShardReads", description="Percentage of sampled reads that the candidate shard key would route to more than one shard but not to every shard.")
    percentage_of_multi_shard_writes: float | None = Field(default=None, alias="percentageOfMultiShardWrites", description="Percentage of sampled writes that the candidate shard key would route to more than one shard but not to every shard.")
    percentage_of_scatter_gather_reads: float | None = Field(default=None, alias="percentageOfScatterGatherReads", description="Percentage of sampled reads that the candidate shard key would broadcast to every shard. Lower is better.")
    percentage_of_scatter_gather_writes: float | None = Field(default=None, alias="percentageOfScatterGatherWrites", description="Percentage of sampled writes that the candidate shard key would broadcast to every shard. Lower is better.")
    percentage_of_single_shard_reads: float | None = Field(default=None, alias="percentageOfSingleShardReads", description="Percentage of sampled reads that the candidate shard key would route to exactly one shard. Higher is better.")
    percentage_of_single_shard_writes: float | None = Field(default=None, alias="percentageOfSingleShardWrites", description="Percentage of sampled writes that the candidate shard key would route to exactly one shard. Higher is better.")
    raw_output: str | None = Field(default=None, alias="rawOutput", description="Unmodified result of the `analyzeShardKey` command, as a JSON string. Its content tracks the MongoDB server version of the analyzed cluster rather than the version of this resource, so members outside the parameters above may appear or change without a new resource version. Do not parse it as a stable contract. `mostCommonValues` is removed from it for callers that cannot read the collection's data. This parameter is absent if MongoDB Cloud could not serialize the command result, which costs the raw view but not the analysis.")
    read_sample_size: ShardKeyReadSampleSize | None = Field(default=None, alias="readSampleSize")
    shard_key: list[dict[str, str]] | None = Field(default=None, alias="shardKey", description="Candidate shard key that was analyzed, given as one object per shard key field in the order the fields form the key. This parameter is absent when MongoDB Cloud has no shard key recorded for the analysis.")
    write_sample_size: ShardKeyWriteSampleSize | None = Field(default=None, alias="writeSampleSize")
