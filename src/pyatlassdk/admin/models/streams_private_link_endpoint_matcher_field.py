"""Generated model for StreamsPrivateLinkEndpointMatcherField. Do not edit manually."""

from __future__ import annotations

from pyatlassdk.admin._enums import CaseInsensitiveEnum

class StreamsPrivateLinkEndpointMatcherField(CaseInsensitiveEnum):
    """Name of the parameter in the target object that MongoDB Cloud checks. The parameter must match all rules for MongoDB Cloud to check for alert configurations."""
    ENDPOINT_ID = "ENDPOINT_ID"
