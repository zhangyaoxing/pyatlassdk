"""Generated resource for ShardingRecommendations. Do not edit manually."""

from __future__ import annotations

from typing import TYPE_CHECKING
from urllib.parse import quote
from pyatlassdk.admin.models.sharding_recommendations_response import ShardingRecommendationsResponse

if TYPE_CHECKING:
    from pyatlassdk.admin.client import AtlasAdminClient


class ShardingRecommendations:
    """Returns Sharding Advisor recommendations for one cluster. Recommendations describe changes that may improve the cluster's data distribution, such as adding shards or sharding a collection, together with the monitored conditions that produced them."""

    def __init__(self, client: AtlasAdminClient) -> None:
        self._client = client

    def get_group_cluster_sharding_recommendations(
        self,
        cluster_name: str,
        group_id: str,
        *,
        envelope: bool | None = None,
        pretty: bool | None = None,
    ) -> ShardingRecommendationsResponse:
        """
        Return Sharding Recommendations for One Cluster

        Returns the active Sharding Advisor recommendations for one cluster. Recommendations
        describe changes that may improve the cluster's data distribution, such as adding shards
        or sharding a collection, together with the monitored conditions that produced them.

        Args:
            cluster_name: Human-readable label that identifies the cluster.
            group_id: Unique 24-hexadecimal digit string that identifies your project. Use the
                [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all
                projects to which the authenticated user has access. **NOTE**: Groups and
                projects are synonymous terms. Your group id is the same as your project id. For
                existing groups, your group/project id remains the same. The resource and
                corresponding endpoints use the term groups.
            envelope: Flag that indicates whether Application wraps the response in an
                `envelope` JSON object. Some API clients cannot access the HTTP response headers
                or status code. To remediate this, set envelope=true in the query. Endpoints
                that return a list of results use the results object as an envelope. Application
                adds the status parameter to the response body.
            pretty: Flag that indicates whether the response body should be in the prettyprint
                format.

        Reference:
            https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-getgroupclustershardingrecommendations
        """
        path = f"/groups/{quote(str(group_id), safe='')}/clusters/{quote(str(cluster_name), safe='')}/shardingRecommendations"
        params = {
            "envelope": envelope,
            "pretty": pretty,
        }
        return self._client.request(
            method="GET",
            path=path,
            params=params,
            response_model=ShardingRecommendationsResponse,
            accept="application/vnd.atlas.2025-03-12+json",
        )
