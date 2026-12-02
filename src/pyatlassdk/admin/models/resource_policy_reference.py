"""Generated model for ResourcePolicyReference. Do not edit manually."""

from __future__ import annotations

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ResourcePolicyReference(BaseModel):
    """Atlas Resource Policy that caused the request to be denied."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    id: str = Field(description="Unique 24-hexadecimal character string that identifies the Atlas Resource Policy.")
    name: str = Field(description="Human-readable label that identifies the Atlas Resource Policy.")
