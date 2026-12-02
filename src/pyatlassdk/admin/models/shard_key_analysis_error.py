"""Generated model for ShardKeyAnalysisError. Do not edit manually."""

from __future__ import annotations

from typing import Annotated, Literal
from pyatlassdk.admin._enums import upper_case

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardKeyAnalysisError(BaseModel):
    """Details of the failure that ended the shard key analysis operation."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    code: Annotated[Literal["NAMESPACE_NOT_FOUND", "COLLECTION_EMPTY", "TIMESERIES_COLLECTION_UNSUPPORTED", "SHARD_KEY_MISSING_SUPPORTING_INDEX", "INSUFFICIENT_CARDINALITY_FOR_DISTRIBUTION", "SHARD_KEY_CONTAINS_ARRAY_FIELD", "SUPPORTING_INDEX_NOT_ASCENDING", "SUPPORTING_INDEX_AMBIGUOUS", "SHARD_KEY_ANALYSIS_TIMED_OUT", "SHARD_KEY_ANALYSIS_FAILED"], BeforeValidator(upper_case)] = Field(description="Reason that the shard key analysis failed. MongoDB Cloud may report additional values in the future without a new resource version, so treat a value this description does not list as a generic failure.")
    message: str = Field(description="Human-readable explanation of the failure. This message describes the classified failure and is not the raw error text from the cluster.")
    retry_strategy: Annotated[Literal["BACKOFF", "NONE"], BeforeValidator(upper_case)] | None = Field(default=None, alias="retryStrategy", description="How to retry a failed shard key analysis. `BACKOFF` indicates that resubmitting the same request after a delay may succeed. `NONE` indicates that the failure describes the collection or the candidate shard key and that resubmitting the same request will fail the same way.")
    retryable: bool = Field(description="Flag that indicates whether submitting the same request again may succeed. This flag is `false` when the failure describes the collection or the candidate shard key, because the same request then fails the same way.")
