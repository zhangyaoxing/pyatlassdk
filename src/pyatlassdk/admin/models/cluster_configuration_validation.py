"""Generated model for ClusterConfigurationValidation. Do not edit manually."""

from __future__ import annotations

from pyatlassdk.admin.models.api_search_deployment_spec_view import ApiSearchDeploymentSpecView
from pyatlassdk.admin.models.cluster_description20240805 import ClusterDescription20240805
from pyatlassdk.admin.models.cluster_description_process_args20240805 import ClusterDescriptionProcessArgs20240805
from pyatlassdk.admin.models.resource_tag import ResourceTag

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ClusterConfigurationValidation(BaseModel):
    """Generated model for ClusterConfigurationValidation."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    advanced_configuration: ClusterDescriptionProcessArgs20240805 | None = Field(default=None, alias="advancedConfiguration")
    cluster_description: ClusterDescription20240805 = Field(alias="clusterDescription")
    cluster_name: str | None = Field(default=None, alias="clusterName", description="Name of the existing cluster to validate against when editing is true.")
    editing: bool = Field(description="When true, validates the configuration as an update to an existing cluster. When false, validates as a new cluster create.")
    search_deployment_spec: ApiSearchDeploymentSpecView | None = Field(default=None, alias="searchDeploymentSpec")
    tags: list[ResourceTag] | None = Field(default=None, description="Optional list of resource tags.")
