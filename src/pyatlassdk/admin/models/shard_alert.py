"""Generated model for ShardAlert. Do not edit manually."""

from __future__ import annotations

from typing import Annotated, Literal
from pyatlassdk.admin._enums import upper_case

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field

class ShardAlert(BaseModel):
    """Open alert on one of the shard's nodes."""
    model_config = ConfigDict(populate_by_name=True, extra="allow")
    message: str = Field(description="Human-readable description of the condition that triggered this alert.")
    severity: Annotated[Literal["INFO", "WARNING", "ERROR", "CRITICAL"], BeforeValidator(upper_case)] = Field(description="Severity that MongoDB Cloud assigned to this alert.")
