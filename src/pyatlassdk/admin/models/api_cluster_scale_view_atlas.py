"""Generated model for ApiClusterScaleViewAtlas. Do not edit manually."""

from __future__ import annotations

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ApiClusterScaleViewAtlas(BaseModel):
    """Information on scaling the cluster to a tier that supports the requested feature. Present only when the feature is unavailable on the cluster's current tier."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    docs_url: str | None = Field(default=None, alias="docsUrl", description="Documentation page describing feature availability by cluster tier.")
    minimum_tier: str | None = Field(default=None, alias="minimumTier", description="Lowest cluster tier that supports the requested feature.")
    scale_url: str | None = Field(default=None, alias="scaleUrl", description="Link to the Atlas UI page that scales the cluster, with the minimum supported tier pre-selected.")
