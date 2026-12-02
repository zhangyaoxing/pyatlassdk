"""Generated resource for ShardKeyAnalyzer. Do not edit manually."""

from __future__ import annotations

from typing import Any, TYPE_CHECKING
from urllib.parse import quote
from pyatlassdk.admin.models.paginated_shard_key_analysis_operation_response import PaginatedShardKeyAnalysisOperationResponse
from pyatlassdk.admin.models.paginated_shard_key_analysis_response import PaginatedShardKeyAnalysisResponse
from pyatlassdk.admin.models.shard_key_analysis_operation_response import ShardKeyAnalysisOperationResponse
from pyatlassdk.admin.models.shard_key_analysis_request import ShardKeyAnalysisRequest
from pyatlassdk.admin.models.shard_key_analysis_response import ShardKeyAnalysisResponse

if TYPE_CHECKING:
    from pyatlassdk.admin.client import AtlasAdminClient


class ShardKeyAnalyzer:
    """Analyzes how well a candidate shard key would distribute a collection across the shards of a cluster. Analyzing a shard key samples documents on a live cluster and does not finish within one request, so it is submitted as a long-running operation: the request returns an operation to poll, and the completed analysis is a separate resource that the operation links to. To receive the most common shard key values, you must have the Project Data Access Read Only role or higher. Otherwise, MongoDB Cloud omits those values, because they come from the collection's data rather than from statistics about it."""

    def __init__(self, client: AtlasAdminClient) -> None:
        self._client = client

    def list_group_cluster_shard_key_analyses(
        self,
        cluster_name: str,
        group_id: str,
        *,
        envelope: bool | None = None,
        include_count: bool | None = None,
        items_per_page: int | None = None,
        page_num: int | None = None,
        pretty: bool | None = None,
    ) -> PaginatedShardKeyAnalysisResponse:
        """
        Return All Shard Key Analyses for One Cluster

        Returns all completed shard key analyses for the specified cluster, newest first. An
        analysis appears here only once the operation that produced it has succeeded, so
        attempts that failed or are still running are absent; read the operations sub-resource
        to see those. MongoDB Cloud retains an analysis for 30 days.

        Args:
            cluster_name: Human-readable label that identifies the cluster with the shard key
                analyses you want to return.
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
            include_count: Flag that indicates whether MongoDB Cloud calculates the total number
                of items for the response. When set to `false`, MongoDB Cloud may skip an
                additional count operation. The response may still include `totalCount` when the
                count is available without additional calculation.
            items_per_page: Number of items that the response returns per page.
            page_num: Number of the page that displays the current set of the total objects that
                the response returns.
            pretty: Flag that indicates whether the response body should be in the prettyprint
                format.

        Reference:
            https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-listgroupclustershardkeyanalyses
        """
        path = f"/groups/{quote(str(group_id), safe='')}/clusters/{quote(str(cluster_name), safe='')}/shardKeyAnalyses"
        params = {
            "envelope": envelope,
            "includeCount": include_count,
            "itemsPerPage": items_per_page,
            "pageNum": page_num,
            "pretty": pretty,
        }
        return self._client.request(
            method="GET",
            path=path,
            params=params,
            response_model=PaginatedShardKeyAnalysisResponse,
            accept="application/vnd.atlas.2025-03-12+json",
        )

    def create_group_cluster_shard_key_analysis(
        self,
        cluster_name: str,
        group_id: str,
        body: ShardKeyAnalysisRequest,
        *,
        envelope: bool | None = None,
        pretty: bool | None = None,
    ) -> Any:
        """
        Create One Shard Key Analysis for One Cluster

        Analyzes how well one candidate shard key would distribute one collection across the
        shards of the specified cluster. This endpoint accepts the request and returns
        immediately: the `Location` header carries the URI of the operation that tracks the
        analysis. Poll that operation until its `status` is terminal, then follow its
        `resultHref` to read the analysis. MongoDB Cloud validates and authorizes the request
        before accepting it, so a rejected submission returns a `4xx` status and never an
        operation in a failed state. A namespace that is well formed but absent cannot be
        detected before the analysis runs and surfaces as a failed operation.

        Args:
            cluster_name: Human-readable label that identifies the cluster that contains the
                collection to analyze.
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
            body: Shard key to analyze, and which metrics to compute for it.

        Reference:
            https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-creategroupclustershardkeyanalysis
        """
        path = f"/groups/{quote(str(group_id), safe='')}/clusters/{quote(str(cluster_name), safe='')}/shardKeyAnalyses"
        params = {
            "envelope": envelope,
            "pretty": pretty,
        }
        return self._client.request(
            method="POST",
            path=path,
            params=params,
            json=body,
            response_model=Any,
            accept="application/vnd.atlas.2025-03-12+json",
            content_type="application/vnd.atlas.2025-03-12+json",
        )

    def list_group_cluster_shard_key_analysis_operations(
        self,
        cluster_name: str,
        group_id: str,
        *,
        envelope: bool | None = None,
        include_count: bool | None = None,
        items_per_page: int | None = None,
        page_num: int | None = None,
        pretty: bool | None = None,
    ) -> PaginatedShardKeyAnalysisOperationResponse:
        """
        Return All Shard Key Analysis Operations for One Cluster

        Returns every shard key analysis attempt for the specified cluster, newest first,
        including attempts that are still running and attempts that failed. Neither of those
        produces an analysis, so this sub-resource is the only place they appear. MongoDB Cloud
        retains an operation for 30 days past its terminal state.

        Args:
            cluster_name: Human-readable label that identifies the cluster with the shard key
                analysis operations you want to return.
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
            include_count: Flag that indicates whether MongoDB Cloud calculates the total number
                of items for the response. When set to `false`, MongoDB Cloud may skip an
                additional count operation. The response may still include `totalCount` when the
                count is available without additional calculation.
            items_per_page: Number of items that the response returns per page.
            page_num: Number of the page that displays the current set of the total objects that
                the response returns.
            pretty: Flag that indicates whether the response body should be in the prettyprint
                format.

        Reference:
            https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-listgroupclustershardkeyanalysisoperations
        """
        path = f"/groups/{quote(str(group_id), safe='')}/clusters/{quote(str(cluster_name), safe='')}/shardKeyAnalyses/operations"
        params = {
            "envelope": envelope,
            "includeCount": include_count,
            "itemsPerPage": items_per_page,
            "pageNum": page_num,
            "pretty": pretty,
        }
        return self._client.request(
            method="GET",
            path=path,
            params=params,
            response_model=PaginatedShardKeyAnalysisOperationResponse,
            accept="application/vnd.atlas.2025-03-12+json",
        )

    def get_group_cluster_shard_key_analysis_operation(
        self,
        cluster_name: str,
        group_id: str,
        operation_id: str,
        *,
        envelope: bool | None = None,
        pretty: bool | None = None,
    ) -> ShardKeyAnalysisOperationResponse:
        """
        Return One Shard Key Analysis Operation for One Cluster

        Returns the progress of one shard key analysis for the specified cluster. Poll this
        resource until `status` reaches a terminal value. On success it carries `resultHref`,
        the URI of the analysis it created; on failure it carries `error`. While the status is
        not terminal it carries `retryAfterSeconds`, how long to wait before polling again.
        MongoDB Cloud retains an operation for 30 days past its terminal state.

        Args:
            cluster_name: Human-readable label that identifies the cluster with the shard key
                analysis operation you want to return.
            group_id: Unique 24-hexadecimal digit string that identifies your project. Use the
                [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all
                projects to which the authenticated user has access. **NOTE**: Groups and
                projects are synonymous terms. Your group id is the same as your project id. For
                existing groups, your group/project id remains the same. The resource and
                corresponding endpoints use the term groups.
            operation_id: Unique 24-hexadecimal digit string that identifies the shard key
                analysis operation to return.
            envelope: Flag that indicates whether Application wraps the response in an
                `envelope` JSON object. Some API clients cannot access the HTTP response headers
                or status code. To remediate this, set envelope=true in the query. Endpoints
                that return a list of results use the results object as an envelope. Application
                adds the status parameter to the response body.
            pretty: Flag that indicates whether the response body should be in the prettyprint
                format.

        Reference:
            https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-getgroupclustershardkeyanalysisoperation
        """
        path = f"/groups/{quote(str(group_id), safe='')}/clusters/{quote(str(cluster_name), safe='')}/shardKeyAnalyses/operations/{quote(str(operation_id), safe='')}"
        params = {
            "envelope": envelope,
            "pretty": pretty,
        }
        return self._client.request(
            method="GET",
            path=path,
            params=params,
            response_model=ShardKeyAnalysisOperationResponse,
            accept="application/vnd.atlas.2025-03-12+json",
        )

    def get_group_cluster_shard_key_analysis(
        self,
        analysis_id: str,
        cluster_name: str,
        group_id: str,
        *,
        envelope: bool | None = None,
        pretty: bool | None = None,
    ) -> ShardKeyAnalysisResponse:
        """
        Return One Shard Key Analysis for One Cluster

        Returns one completed shard key analysis for the specified cluster. This resource exists
        only once the operation that produced it has succeeded and reports no operation status
        of its own. MongoDB Cloud retains an analysis for 30 days.

        Args:
            analysis_id: Unique 24-hexadecimal digit string that identifies the shard key
                analysis to return.
            cluster_name: Human-readable label that identifies the cluster with the shard key
                analysis you want to return.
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
            https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-getgroupclustershardkeyanalysis
        """
        path = f"/groups/{quote(str(group_id), safe='')}/clusters/{quote(str(cluster_name), safe='')}/shardKeyAnalyses/{quote(str(analysis_id), safe='')}"
        params = {
            "envelope": envelope,
            "pretty": pretty,
        }
        return self._client.request(
            method="GET",
            path=path,
            params=params,
            response_model=ShardKeyAnalysisResponse,
            accept="application/vnd.atlas.2025-03-12+json",
        )
