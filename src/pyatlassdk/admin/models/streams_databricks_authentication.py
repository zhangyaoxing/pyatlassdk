"""Generated model for StreamsDatabricksAuthentication. Do not edit manually."""

from __future__ import annotations

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class StreamsDatabricksAuthentication(BaseModel):
    """Databricks service principal credentials used to obtain an OAuth token."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    client_id: str = Field(alias="clientId", description="OAuth client ID of the Databricks service principal.")
    client_secret: str = Field(alias="clientSecret", description="OAuth client secret of the Databricks service principal. Never returned in responses; omit or leave blank on update to keep the stored secret.")
