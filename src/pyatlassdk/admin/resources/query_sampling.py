"""Generated resource for QuerySampling. Do not edit manually."""

from __future__ import annotations

from typing import Any, TYPE_CHECKING
from urllib.parse import quote
from pyatlassdk.admin.models.query_sampling_create_request import QuerySamplingCreateRequest
from pyatlassdk.admin.models.query_sampling_response import QuerySamplingResponse

if TYPE_CHECKING:
    from pyatlassdk.admin.client import AtlasAdminClient


class QuerySampling:
    """Starts, returns, and stops query sampling on one namespace of one cluster. Sampled queries feed the shard key analysis for the namespace."""

    def __init__(self, client: AtlasAdminClient) -> None:
        self._client = client

    def create_group_cluster_query_sampling(
        self,
        cluster_name: str,
        group_id: str,
        body: QuerySamplingCreateRequest,
        *,
        envelope: bool | None = None,
        pretty: bool | None = None,
    ) -> QuerySamplingResponse:
        """
        Create Query Sampling for One Namespace

        Starts query sampling on one namespace of the specified cluster. Sampled queries feed
        the shard key analysis for the namespace. The response reports the observed sampling
        state, in which `active` may still be false: the cluster applies the sampling
        configuration asynchronously.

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
            body: Namespace on which to start query sampling.

        Reference:
            https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-creategroupclusterquerysampling
        """
        path = f"/groups/{quote(str(group_id), safe='')}/clusters/{quote(str(cluster_name), safe='')}/querySampling"
        params = {
            "envelope": envelope,
            "pretty": pretty,
        }
        return self._client.request(
            method="POST",
            path=path,
            params=params,
            json=body,
            response_model=QuerySamplingResponse,
            accept="application/vnd.atlas.2025-03-12+json",
            content_type="application/vnd.atlas.2025-03-12+json",
        )

    def delete_group_cluster_query_sampling(
        self,
        cluster_name: str,
        group_id: str,
        namespace: str,
        *,
        envelope: bool | None = None,
        pretty: bool | None = None,
    ) -> Any:
        """
        Remove Query Sampling from One Namespace

        Stops query sampling on one namespace of the specified cluster.

        Args:
            cluster_name: Human-readable label that identifies the cluster.
            group_id: Unique 24-hexadecimal digit string that identifies your project. Use the
                [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all
                projects to which the authenticated user has access. **NOTE**: Groups and
                projects are synonymous terms. Your group id is the same as your project id. For
                existing groups, your group/project id remains the same. The resource and
                corresponding endpoints use the term groups.
            namespace: Human-readable label that identifies the namespace
                (`<database>.<collection>`) on which queries are sampled.
            envelope: Flag that indicates whether Application wraps the response in an
                `envelope` JSON object. Some API clients cannot access the HTTP response headers
                or status code. To remediate this, set envelope=true in the query. Endpoints
                that return a list of results use the results object as an envelope. Application
                adds the status parameter to the response body.
            pretty: Flag that indicates whether the response body should be in the prettyprint
                format.

        Reference:
            https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-deletegroupclusterquerysampling
        """
        path = f"/groups/{quote(str(group_id), safe='')}/clusters/{quote(str(cluster_name), safe='')}/querySampling/{quote(str(namespace), safe='')}"
        params = {
            "envelope": envelope,
            "pretty": pretty,
        }
        return self._client.request(
            method="DELETE",
            path=path,
            params=params,
            response_model=Any,
            accept="application/vnd.atlas.2025-03-12+json",
        )

    def get_group_cluster_query_sampling(
        self,
        cluster_name: str,
        group_id: str,
        namespace: str,
        *,
        envelope: bool | None = None,
        pretty: bool | None = None,
    ) -> QuerySamplingResponse:
        """
        Return Query Sampling State for One Namespace

        Returns the query sampling state of one namespace of the specified cluster, including
        counters for the operations sampled so far. Returns 404 if query sampling is not
        configured on the namespace. `active` becomes true asynchronously after query sampling
        starts.

        Args:
            cluster_name: Human-readable label that identifies the cluster.
            group_id: Unique 24-hexadecimal digit string that identifies your project. Use the
                [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all
                projects to which the authenticated user has access. **NOTE**: Groups and
                projects are synonymous terms. Your group id is the same as your project id. For
                existing groups, your group/project id remains the same. The resource and
                corresponding endpoints use the term groups.
            namespace: Human-readable label that identifies the namespace
                (`<database>.<collection>`) on which queries are sampled.
            envelope: Flag that indicates whether Application wraps the response in an
                `envelope` JSON object. Some API clients cannot access the HTTP response headers
                or status code. To remediate this, set envelope=true in the query. Endpoints
                that return a list of results use the results object as an envelope. Application
                adds the status parameter to the response body.
            pretty: Flag that indicates whether the response body should be in the prettyprint
                format.

        Reference:
            https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-getgroupclusterquerysampling
        """
        path = f"/groups/{quote(str(group_id), safe='')}/clusters/{quote(str(cluster_name), safe='')}/querySampling/{quote(str(namespace), safe='')}"
        params = {
            "envelope": envelope,
            "pretty": pretty,
        }
        return self._client.request(
            method="GET",
            path=path,
            params=params,
            response_model=QuerySamplingResponse,
            accept="application/vnd.atlas.2025-03-12+json",
        )
