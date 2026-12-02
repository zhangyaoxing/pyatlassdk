"""Generated model for StreamsSnowflakeAuthentication. Do not edit manually."""

from __future__ import annotations

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class StreamsSnowflakeAuthentication(BaseModel):
    """Snowflake service user and key pair used to authenticate to Snowflake."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    account: str = Field(description="Snowflake account identifier.")
    private_key: str = Field(alias="privateKey", description="Private key of the service user's key pair. Never returned in responses; omit or leave blank on update to keep the stored key.")
    role: str = Field(description="Snowflake role the service user assumes.")
    user: str = Field(description="Snowflake service user.")
