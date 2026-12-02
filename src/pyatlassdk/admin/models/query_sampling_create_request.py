"""Generated model for QuerySamplingCreateRequest. Do not edit manually."""

from __future__ import annotations

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class QuerySamplingCreateRequest(BaseModel):
    """Namespace on which to start query sampling."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    namespace: str = Field(description="Human-readable label that identifies the namespace (`<database>.<collection>`) on which to sample queries.")
