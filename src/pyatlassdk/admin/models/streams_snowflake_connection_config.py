"""Generated model for StreamsSnowflakeConnectionConfig. Do not edit manually."""

from __future__ import annotations

from pyatlassdk.admin.models.streams_snowflake_authentication import StreamsSnowflakeAuthentication

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class StreamsSnowflakeConnectionConfig(BaseModel):
    """Snowflake settings for a connection."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    authentication: StreamsSnowflakeAuthentication
