"""Generated model for ClusterConfigurationValidationError. Do not edit manually."""

from __future__ import annotations

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ClusterConfigurationValidationError(BaseModel):
    """Generated model for ClusterConfigurationValidationError."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    error_code: str | None = Field(default=None, alias="errorCode", description="Machine-readable error code identifying the type of validation failure.")
    validation_issue: str | None = Field(default=None, alias="validationIssue", description="Description of the validation failure.")
