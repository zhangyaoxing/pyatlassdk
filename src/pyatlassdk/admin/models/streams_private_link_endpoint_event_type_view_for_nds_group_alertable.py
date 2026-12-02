"""Generated model for StreamsPrivateLinkEndpointEventTypeViewForNdsGroupAlertable. Do not edit manually."""

from __future__ import annotations

from pyatlassdk.admin._enums import CaseInsensitiveEnum

class StreamsPrivateLinkEndpointEventTypeViewForNdsGroupAlertable(CaseInsensitiveEnum):
    """Event type that triggers an alert."""
    STREAMS_PRIVATE_LINK_ENDPOINT_UNUSED_FIRST_WARNING = "STREAMS_PRIVATE_LINK_ENDPOINT_UNUSED_FIRST_WARNING"
    STREAMS_PRIVATE_LINK_ENDPOINT_UNUSED_SECOND_WARNING = "STREAMS_PRIVATE_LINK_ENDPOINT_UNUSED_SECOND_WARNING"
    STREAMS_PRIVATE_LINK_ENDPOINT_UNUSED_DELETED = "STREAMS_PRIVATE_LINK_ENDPOINT_UNUSED_DELETED"
