"""Generated resource for ShardingInsights. Do not edit manually."""

from __future__ import annotations

from typing import Literal, TYPE_CHECKING
from datetime import datetime
from urllib.parse import quote
from pyatlassdk.admin.models.cluster_shard_measurements_response import ClusterShardMeasurementsResponse
from pyatlassdk.admin.models.paginated_shard_metrics_response import PaginatedShardMetricsResponse
from pyatlassdk.admin.models.shard_measurements_response import ShardMeasurementsResponse
from pyatlassdk.admin.models.shard_metrics_response import ShardMetricsResponse
from pyatlassdk.admin.models.sharding_insights_response import ShardingInsightsResponse

if TYPE_CHECKING:
    from pyatlassdk.admin.client import AtlasAdminClient


class ShardingInsights:
    """Returns the cluster-level sharding state of one sharded cluster, including the balancer state, config server availability, and the configured balancing window."""

    def __init__(self, client: AtlasAdminClient) -> None:
        self._client = client

    def list_group_cluster_shard_metrics(
        self,
        cluster_name: str,
        group_id: str,
        *,
        envelope: bool | None = None,
        include_count: bool | None = None,
        items_per_page: int | None = None,
        page_num: int | None = None,
        pretty: bool | None = None,
    ) -> PaginatedShardMetricsResponse:
        """
        Return All Shards in One Cluster

        Returns the size and load of every shard in one sharded cluster. Each shard reports the
        data it stores, the CPU utilization of its nodes, the read and write operations it
        served, and any conditions that MongoDB Cloud observed relative to the rest of the
        cluster. To retrieve more details about a shard such as the latency, cache throughput
        and open alerts, request with an exact replica set name.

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
            https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-listgroupclustershardmetrics
        """
        path = f"/groups/{quote(str(group_id), safe='')}/clusters/{quote(str(cluster_name), safe='')}/shardMetrics"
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
            response_model=PaginatedShardMetricsResponse,
            accept="application/vnd.atlas.2025-03-12+json",
        )

    def get_group_cluster_shard_metric(
        self,
        cluster_name: str,
        group_id: str,
        replica_set_name: str,
        *,
        envelope: bool | None = None,
        pretty: bool | None = None,
    ) -> ShardMetricsResponse:
        """
        Return One Shard in One Cluster

        Returns the size, load and open alerts of one shard in one sharded cluster. Returns
        everything the list method returns for this shard, plus its read latency, its WiredTiger
        cache throughput, its queued range deletion tasks, and the alerts open on its nodes.

        Args:
            cluster_name: Human-readable label that identifies the cluster.
            group_id: Unique 24-hexadecimal digit string that identifies your project. Use the
                [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all
                projects to which the authenticated user has access. **NOTE**: Groups and
                projects are synonymous terms. Your group id is the same as your project id. For
                existing groups, your group/project id remains the same. The resource and
                corresponding endpoints use the term groups.
            replica_set_name: Name of the replica set that identifies the shard.
            envelope: Flag that indicates whether Application wraps the response in an
                `envelope` JSON object. Some API clients cannot access the HTTP response headers
                or status code. To remediate this, set envelope=true in the query. Endpoints
                that return a list of results use the results object as an envelope. Application
                adds the status parameter to the response body.
            pretty: Flag that indicates whether the response body should be in the prettyprint
                format.

        Reference:
            https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-getgroupclustershardmetric
        """
        path = f"/groups/{quote(str(group_id), safe='')}/clusters/{quote(str(cluster_name), safe='')}/shardMetrics/{quote(str(replica_set_name), safe='')}"
        params = {
            "envelope": envelope,
            "pretty": pretty,
        }
        return self._client.request(
            method="GET",
            path=path,
            params=params,
            response_model=ShardMetricsResponse,
            accept="application/vnd.atlas.2025-03-12+json",
        )

    def get_group_cluster_shard_metric_measurements(
        self,
        cluster_name: str,
        group_id: str,
        replica_set_name: str,
        *,
        end: datetime | None = None,
        envelope: bool | None = None,
        granularity: Literal["PT30S", "PT1M", "PT3M", "PT15M", "PT1H", "PT3H"] | None = None,
        m: list[Literal["SYSTEM_CPU", "SYSTEM_MEMORY", "SYSTEM_NETWORK", "DISK_IOPS", "DISK_LATENCY", "DISK_THROUGHPUT", "DISK_SPACE", "CONNECTIONS", "OPCOUNTERS", "QUEUES", "REPLICATION_LAG"]] | None = None,
        node_type: Literal["ALL", "PRIMARIES", "SECONDARIES"] | None = None,
        period: str | None = None,
        pretty: bool | None = None,
        start: datetime | None = None,
    ) -> ShardMeasurementsResponse:
        """
        Return Measurements for One Shard

        Returns time series of the requested measurements for one shard of the specified sharded
        cluster. The series average the readings of the shard's member processes selected by
        `nodeType`. Responds with a 404 only when no shard with the given `replicaSetName`
        exists in the cluster; a shard that exists but has no readings yet returns series of
        `null` data points. Each series carries one data point per `granularity` interval,
        starting at `start` and not passing `end`. A data point's `value` is `null` when MongoDB
        Cloud has no reading for that interval; this includes the first minutes after a cluster
        or shard is created, before its metrics are collected, so `null` must not be read as
        zero load. Set `period`, or set both `start` and `end`; when neither is set, the
        response covers the last hour. A request whose window and `granularity` would produce
        more than 1000 data points per series is rejected.

        Args:
            cluster_name: Human-readable label that identifies the cluster.
            group_id: Unique 24-hexadecimal digit string that identifies your project. Use the
                [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all
                projects to which the authenticated user has access. **NOTE**: Groups and
                projects are synonymous terms. Your group id is the same as your project id. For
                existing groups, your group/project id remains the same. The resource and
                corresponding endpoints use the term groups.
            replica_set_name: Human-readable label that identifies the shard, as the replica set
                name of its members.
            end: Date and time when MongoDB Cloud stops reporting the metrics. This parameter
                expresses its value in the ISO 8601 timestamp format in UTC. Include this
                parameter when you do not set **period**.
            envelope: Flag that indicates whether Application wraps the response in an
                `envelope` JSON object. Some API clients cannot access the HTTP response headers
                or status code. To remediate this, set envelope=true in the query. Endpoints
                that return a list of results use the results object as an envelope. Application
                adds the status parameter to the response body.
            granularity: Interval between consecutive data points, in ISO 8601 duration format.
                If omitted, MongoDB Cloud chooses the resolution from the width of the window.
            m: One or more measurements to return. If omitted, the resource returns all
                measurements. To specify multiple values for `m`, repeat the `m` parameter for
                each value.
            node_type: Members of the shard whose readings are averaged into the shard's series.
            period: Duration over which Atlas reports the metrics. This parameter expresses its
                value in the ISO 8601 duration format in UTC. Include this parameter when you do
                not set **start** and **end**.
            pretty: Flag that indicates whether the response body should be in the prettyprint
                format.
            start: Date and time when MongoDB Cloud begins reporting the metrics. This parameter
                expresses its value in the ISO 8601 timestamp format in UTC. Include this
                parameter when you do not set **period**.

        Reference:
            https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-getgroupclustershardmetricmeasurements
        """
        path = f"/groups/{quote(str(group_id), safe='')}/clusters/{quote(str(cluster_name), safe='')}/shardMetrics/{quote(str(replica_set_name), safe='')}/measurements"
        params = {
            "end": end,
            "envelope": envelope,
            "granularity": granularity,
            "m": m,
            "nodeType": node_type,
            "period": period,
            "pretty": pretty,
            "start": start,
        }
        return self._client.request(
            method="GET",
            path=path,
            params=params,
            response_model=ShardMeasurementsResponse,
            accept="application/vnd.atlas.2025-03-12+json",
        )

    def list_group_cluster_shard_metric_measurements(
        self,
        cluster_name: str,
        group_id: str,
        *,
        end: datetime | None = None,
        envelope: bool | None = None,
        granularity: Literal["PT30S", "PT1M", "PT3M", "PT15M", "PT1H", "PT3H"] | None = None,
        m: list[Literal["SYSTEM_CPU", "SYSTEM_MEMORY", "SYSTEM_NETWORK", "DISK_IOPS", "DISK_LATENCY", "DISK_THROUGHPUT", "DISK_SPACE", "CONNECTIONS", "OPCOUNTERS", "QUEUES", "REPLICATION_LAG"]] | None = None,
        node_type: Literal["ALL", "PRIMARIES", "SECONDARIES"] | None = None,
        period: str | None = None,
        pretty: bool | None = None,
        start: datetime | None = None,
    ) -> ClusterShardMeasurementsResponse:
        """
        Return Measurements for All Shards of One Cluster

        Returns time series of the requested measurements for every shard of the specified
        sharded cluster, one series per shard and measurement. Each shard's series averages the
        readings of its member processes selected by `nodeType`. Each series carries one data
        point per `granularity` interval, starting at `start` and not passing `end`. A data
        point's `value` is `null` when MongoDB Cloud has no reading for that interval; this
        includes the first minutes after a cluster or shard is created, before its metrics are
        collected, so `null` must not be read as zero load. Set `period`, or set both `start`
        and `end`; when neither is set, the response covers the last hour. A request whose
        window and `granularity` would produce more than 1000 data points per series is
        rejected.

        Args:
            cluster_name: Human-readable label that identifies the cluster.
            group_id: Unique 24-hexadecimal digit string that identifies your project. Use the
                [/groups](#tag/Projects/operation/listProjects) endpoint to retrieve all
                projects to which the authenticated user has access. **NOTE**: Groups and
                projects are synonymous terms. Your group id is the same as your project id. For
                existing groups, your group/project id remains the same. The resource and
                corresponding endpoints use the term groups.
            end: Date and time when MongoDB Cloud stops reporting the metrics. This parameter
                expresses its value in the ISO 8601 timestamp format in UTC. Include this
                parameter when you do not set **period**.
            envelope: Flag that indicates whether Application wraps the response in an
                `envelope` JSON object. Some API clients cannot access the HTTP response headers
                or status code. To remediate this, set envelope=true in the query. Endpoints
                that return a list of results use the results object as an envelope. Application
                adds the status parameter to the response body.
            granularity: Interval between consecutive data points, in ISO 8601 duration format.
                If omitted, MongoDB Cloud chooses the resolution from the width of the window.
            m: One or more measurements to return. If omitted, the resource returns all
                measurements. To specify multiple values for `m`, repeat the `m` parameter for
                each value.
            node_type: Members of each shard whose readings are averaged into the shard's
                series.
            period: Duration over which Atlas reports the metrics. This parameter expresses its
                value in the ISO 8601 duration format in UTC. Include this parameter when you do
                not set **start** and **end**.
            pretty: Flag that indicates whether the response body should be in the prettyprint
                format.
            start: Date and time when MongoDB Cloud begins reporting the metrics. This parameter
                expresses its value in the ISO 8601 timestamp format in UTC. Include this
                parameter when you do not set **period**.

        Reference:
            https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-listgroupclustershardmetricmeasurements
        """
        path = f"/groups/{quote(str(group_id), safe='')}/clusters/{quote(str(cluster_name), safe='')}/shardMetrics:listMeasurements"
        params = {
            "end": end,
            "envelope": envelope,
            "granularity": granularity,
            "m": m,
            "nodeType": node_type,
            "period": period,
            "pretty": pretty,
            "start": start,
        }
        return self._client.request(
            method="GET",
            path=path,
            params=params,
            response_model=ClusterShardMeasurementsResponse,
            accept="application/vnd.atlas.2025-03-12+json",
        )

    def get_group_cluster_sharding_insights(
        self,
        cluster_name: str,
        group_id: str,
        *,
        envelope: bool | None = None,
        pretty: bool | None = None,
    ) -> ShardingInsightsResponse:
        """
        Return Sharding Insights for One Cluster

        Returns the cluster-level sharding state of one sharded cluster: the number of shards,
        the balancer state, the availability of the config servers, and the configured balancing
        window.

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
            https://www.mongodb.com/docs/api/doc/atlas-admin-api-v2/operation/operation-getgroupclustershardinginsights
        """
        path = f"/groups/{quote(str(group_id), safe='')}/clusters/{quote(str(cluster_name), safe='')}/shardingInsights"
        params = {
            "envelope": envelope,
            "pretty": pretty,
        }
        return self._client.request(
            method="GET",
            path=path,
            params=params,
            response_model=ShardingInsightsResponse,
            accept="application/vnd.atlas.2025-03-12+json",
        )
