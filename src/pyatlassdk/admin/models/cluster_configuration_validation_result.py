"""Generated model for ClusterConfigurationValidationResult. Do not edit manually."""

from __future__ import annotations

from pyatlassdk.admin.models.cluster_configuration_validation_error import ClusterConfigurationValidationError

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ClusterConfigurationValidationResult(BaseModel):
    """Generated model for ClusterConfigurationValidationResult."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    errors: list[ClusterConfigurationValidationError] | None = Field(default=None, description="List of validation errors, present only when valid is false.")
    valid: bool | None = Field(default=None, description="Whether the cluster configuration is valid.")
