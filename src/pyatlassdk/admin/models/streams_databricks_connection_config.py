"""Generated model for StreamsDatabricksConnectionConfig. Do not edit manually."""

from __future__ import annotations

from pyatlassdk.admin.models.streams_databricks_authentication import StreamsDatabricksAuthentication

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class StreamsDatabricksConnectionConfig(BaseModel):
    """Databricks settings for a connection."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    authentication: StreamsDatabricksAuthentication
