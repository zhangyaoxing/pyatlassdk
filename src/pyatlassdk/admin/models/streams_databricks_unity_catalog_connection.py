"""Generated model for StreamsDatabricksUnityCatalogConnection. Do not edit manually."""

from __future__ import annotations

from typing import Annotated, Literal
from pyatlassdk.admin._enums import upper_case
from pyatlassdk.admin.models.link import Link
from pyatlassdk.admin.models.streams_databricks_connection_config import StreamsDatabricksConnectionConfig

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class StreamsDatabricksUnityCatalogConnection(BaseModel):
    """The configuration for a Databricks Unity Catalog connection."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    error_message: str | None = Field(default=None, alias="errorMessage", description="Connection error message.")
    id: str | None = Field(default=None, description="Unique identifier of the connection.")
    links: list[Link] | None = Field(default=None, description="List of one or more Uniform Resource Locators (URLs) that point to API sub-resources, related API resources, or both. RFC 5988 outlines these relationships.")
    name: str | None = Field(default=None, description="Human-readable label that identifies the stream connection. For the Sample type, this is the name of the sample source.")
    region: str | None = Field(default=None, description="Connection region.")
    state: Annotated[Literal["PENDING", "READY", "DELETING", "FAILED"], BeforeValidator(upper_case)] | None = Field(default=None, description="Connection state.")
    type: Literal["Kafka", "Cluster", "Sample", "Https", "AzureBlobStorage", "AWSLambda", "AWSKinesisDataStreams", "SchemaRegistry", "GCPPubSub", "DataCatalog"] | None = Field(default=None, description="Connection type.")
    catalog_url: str = Field(alias="catalogUrl", description="Base HTTPS URL of the catalog. Must be on the provider's domain: `*.cloud.databricks.com` or `*.azuredatabricks.net` for Databricks Unity, and `*.snowflakecomputing.com` for Snowflake Horizon.")
    catalog_provider: Annotated[Literal["DATABRICKS_UNITY"], BeforeValidator(upper_case)] = Field(alias="catalogProvider", description="Catalog system the connection points at. Cannot be changed after creation.")
    databricks: StreamsDatabricksConnectionConfig
