"""Generated model for ShardKeyAnalysisOperationResponse. Do not edit manually."""

from __future__ import annotations

from typing import Annotated, Literal
from datetime import datetime
from pyatlassdk.admin._enums import upper_case
from pyatlassdk.admin.models.shard_key_analysis_error import ShardKeyAnalysisError

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardKeyAnalysisOperationResponse(BaseModel):
    """Progress of one shard key analysis. Poll this resource until `status` reaches a terminal value, then follow `resultHref` to read the analysis."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    created_at: datetime = Field(alias="createdAt", description="Date and time when MongoDB Cloud accepted this operation (ISO 8601 format in UTC).")
    error: ShardKeyAnalysisError | None = None
    expires_at: datetime = Field(alias="expiresAt", description="Date and time when MongoDB Cloud stops returning this operation (ISO 8601 format in UTC). Reads after this time return an HTTP 404 status. This value derives from `updatedAt`, so it advances with each state change while the operation is running and settles only once the operation is terminal.")
    operation_id: str = Field(alias="operationId", description="Unique 24-hexadecimal digit string that identifies this operation. When the operation succeeds, the analysis it created carries the same identifier.")
    operation_type: Annotated[Literal["CREATE"], BeforeValidator(upper_case)] = Field(alias="operationType", description="Kind of change the operation makes. Submitting a shard key analysis creates an analysis resource, so the operation type is always `CREATE`.")
    result_href: str | None = Field(default=None, alias="resultHref", description="URI of the analysis this operation created. MongoDB Cloud returns this parameter only when `status` is `SUCCEEDED`.")
    retry_after_seconds: int | None = Field(default=None, alias="retryAfterSeconds", description="Number of seconds to wait before polling this operation again. MongoDB Cloud returns this parameter only while `status` is not terminal.")
    status: Annotated[Literal["PENDING", "IN_PROGRESS", "SUCCEEDED", "FAILED", "CANCELED", "SUPERSEDED"], BeforeValidator(upper_case)] = Field(description="State of the shard key analysis operation. `PENDING` and `IN_PROGRESS` are non-terminal; `SUCCEEDED`, `FAILED`, `CANCELED` and `SUPERSEDED` are terminal. MongoDB Cloud currently reports only `PENDING`, `SUCCEEDED` and `FAILED`. The remaining values are reserved and may be reported in the future without a new resource version.")
    updated_at: datetime = Field(alias="updatedAt", description="Date and time when this operation last changed state (ISO 8601 format in UTC). Once the operation is terminal, this is when it finished.")
