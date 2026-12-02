"""Unit tests for the new sharding-related Atlas Admin API resources."""

from __future__ import annotations

import json
from urllib.parse import parse_qs

import httpx
import pytest

from conftest import Recorder, admin_client
from pyatlassdk.admin.models.cluster_shard_measurements_response import (
    ClusterShardMeasurementsResponse,
)
from pyatlassdk.admin.models.paginated_shard_key_analysis_operation_response import (
    PaginatedShardKeyAnalysisOperationResponse,
)
from pyatlassdk.admin.models.paginated_shard_key_analysis_response import (
    PaginatedShardKeyAnalysisResponse,
)
from pyatlassdk.admin.models.paginated_shard_metrics_response import (
    PaginatedShardMetricsResponse,
)
from pyatlassdk.admin.models.query_sampling_create_request import QuerySamplingCreateRequest
from pyatlassdk.admin.models.query_sampling_response import QuerySamplingResponse
from pyatlassdk.admin.models.shard_key_analysis_operation_response import (
    ShardKeyAnalysisOperationResponse,
)
from pyatlassdk.admin.models.shard_key_analysis_request import ShardKeyAnalysisRequest
from pyatlassdk.admin.models.shard_key_analysis_response import ShardKeyAnalysisResponse
from pyatlassdk.admin.models.shard_measurements_response import ShardMeasurementsResponse
from pyatlassdk.admin.models.shard_metrics_response import ShardMetricsResponse
from pyatlassdk.admin.models.sharding_insights_response import ShardingInsightsResponse
from pyatlassdk.admin.models.sharding_recommendation_add_shards import (
    ShardingRecommendationAddShards,
)
from pyatlassdk.admin.models.sharding_recommendation_shard_cluster import (
    ShardingRecommendationShardCluster,
)
from pyatlassdk.admin.models.sharding_recommendation_shard_collection import (
    ShardingRecommendationShardCollection,
)
from pyatlassdk.admin.models.sharding_recommendations_response import (
    ShardingRecommendationsResponse,
)

GROUP_ID = "64f0c2a1b8f4e2a1c3d4e5f6"
CLUSTER = "cluster"
NAMESPACE = "db.collection"
PREFIX = f"/api/groups/{GROUP_ID}/clusters/{CLUSTER}"
ACCEPT = "application/vnd.atlas.2025-03-12+json"
NOW = "2026-01-01T00:00:00Z"


def respond(recorder: Recorder, body: object, status: int = 200) -> None:
    recorder.response = lambda request: httpx.Response(status, json=body)


def respond_empty(recorder: Recorder, status: int = 204) -> None:
    recorder.response = lambda request: httpx.Response(status)


def query_params(recorder: Recorder) -> dict[str, list[str]]:
    return parse_qs(recorder.last.url.query.decode())


# --------------------------------------------------------------------------- query sampling


SAMPLING = {
    "active": True,
    "namespace": NAMESPACE,
    "sampledReadsBytes": 1024,
    "sampledReadsCount": 10,
    "sampledWritesBytes": 512,
    "sampledWritesCount": 5,
    "samplesPerSecond": 0.5,
    "startTime": NOW,
}


def test_query_sampling_create(recorder: Recorder) -> None:
    respond(recorder, SAMPLING)
    client = admin_client(recorder)

    result = client.query_sampling.create_group_cluster_query_sampling(
        CLUSTER,
        GROUP_ID,
        QuerySamplingCreateRequest(namespace=NAMESPACE),
        envelope=True,
    )

    assert isinstance(result, QuerySamplingResponse)
    assert result.active is True
    assert result.samples_per_second == 0.5
    assert recorder.last.method == "POST"
    assert recorder.last.url.path == f"{PREFIX}/querySampling"
    assert recorder.last.headers["accept"] == ACCEPT
    assert recorder.last.headers["content-type"] == ACCEPT
    assert json.loads(recorder.last.content) == {"namespace": NAMESPACE}
    assert query_params(recorder)["envelope"] == ["true"]


def test_query_sampling_get(recorder: Recorder) -> None:
    respond(recorder, SAMPLING)
    client = admin_client(recorder)

    result = client.query_sampling.get_group_cluster_query_sampling(
        CLUSTER,
        GROUP_ID,
        NAMESPACE,
        pretty=True,
    )

    assert isinstance(result, QuerySamplingResponse)
    assert result.namespace == NAMESPACE
    assert recorder.last.method == "GET"
    assert recorder.last.url.path == f"{PREFIX}/querySampling/{NAMESPACE}"
    assert query_params(recorder)["pretty"] == ["true"]


def test_query_sampling_delete_handles_empty_success(recorder: Recorder) -> None:
    respond_empty(recorder)
    client = admin_client(recorder)

    result = client.query_sampling.delete_group_cluster_query_sampling(
        CLUSTER,
        GROUP_ID,
        NAMESPACE,
    )

    assert result is None
    assert recorder.last.method == "DELETE"
    assert recorder.last.url.path == f"{PREFIX}/querySampling/{NAMESPACE}"


# --------------------------------------------------------------------------- shard key analyzer


ANALYSIS = {
    "id": "analysis-1",
    "namespace": NAMESPACE,
    "createdAt": NOW,
    "expiresAt": "2026-01-02T00:00:00Z",
    "shardKey": [{"field": "hashed"}],
}


OPERATION = {
    "operationId": "operation-1",
    "operationType": "CREATE",
    "status": "SUCCEEDED",
    "createdAt": NOW,
    "updatedAt": NOW,
    "expiresAt": "2026-01-02T00:00:00Z",
}


def test_shard_key_analyzer_list_analyses(recorder: Recorder) -> None:
    respond(recorder, {"results": [ANALYSIS], "totalCount": 1})
    client = admin_client(recorder)

    result = client.shard_key_analyzer.list_group_cluster_shard_key_analyses(
        CLUSTER,
        GROUP_ID,
        envelope=True,
        include_count=True,
        items_per_page=25,
        page_num=2,
        pretty=True,
    )

    assert isinstance(result, PaginatedShardKeyAnalysisResponse)
    assert isinstance(result.results[0], ShardKeyAnalysisResponse)
    assert result.results[0].namespace == NAMESPACE
    assert recorder.last.method == "GET"
    assert recorder.last.url.path == f"{PREFIX}/shardKeyAnalyses"
    params = query_params(recorder)
    assert params["includeCount"] == ["true"]
    assert params["itemsPerPage"] == ["25"]
    assert params["pageNum"] == ["2"]


def test_shard_key_analyzer_create(recorder: Recorder) -> None:
    respond(recorder, {"operationId": "operation-1"}, status=202)
    client = admin_client(recorder)

    result = client.shard_key_analyzer.create_group_cluster_shard_key_analysis(
        CLUSTER,
        GROUP_ID,
        ShardKeyAnalysisRequest(
            namespace=NAMESPACE,
            shard_key=[{"field": "hashed"}],
            include_key_characteristics=True,
        ),
    )

    assert result == {"operationId": "operation-1"}
    assert recorder.last.method == "POST"
    assert recorder.last.url.path == f"{PREFIX}/shardKeyAnalyses"
    assert recorder.last.headers["content-type"] == ACCEPT
    assert json.loads(recorder.last.content) == {
        "namespace": NAMESPACE,
        "shardKey": [{"field": "hashed"}],
        "includeKeyCharacteristics": True,
    }


def test_shard_key_analyzer_list_operations(recorder: Recorder) -> None:
    respond(recorder, {"results": [OPERATION]})
    client = admin_client(recorder)

    result = client.shard_key_analyzer.list_group_cluster_shard_key_analysis_operations(
        CLUSTER,
        GROUP_ID,
        page_num=1,
    )

    assert isinstance(result, PaginatedShardKeyAnalysisOperationResponse)
    assert isinstance(result.results[0], ShardKeyAnalysisOperationResponse)
    assert result.results[0].operation_id == "operation-1"
    assert recorder.last.url.path == f"{PREFIX}/shardKeyAnalyses/operations"
    assert query_params(recorder)["pageNum"] == ["1"]


def test_shard_key_analyzer_get_operation(recorder: Recorder) -> None:
    respond(recorder, OPERATION)
    client = admin_client(recorder)

    result = client.shard_key_analyzer.get_group_cluster_shard_key_analysis_operation(
        CLUSTER,
        GROUP_ID,
        "operation-1",
    )

    assert isinstance(result, ShardKeyAnalysisOperationResponse)
    assert result.status == "SUCCEEDED"
    assert recorder.last.url.path == f"{PREFIX}/shardKeyAnalyses/operations/operation-1"


def test_shard_key_analyzer_get_analysis(recorder: Recorder) -> None:
    respond(recorder, ANALYSIS)
    client = admin_client(recorder)

    result = client.shard_key_analyzer.get_group_cluster_shard_key_analysis(
        "analysis-1",
        CLUSTER,
        GROUP_ID,
    )

    assert isinstance(result, ShardKeyAnalysisResponse)
    assert result.id == "analysis-1"
    assert result.shard_key == [{"field": "hashed"}]
    assert recorder.last.url.path == f"{PREFIX}/shardKeyAnalyses/analysis-1"


# --------------------------------------------------------------------------- sharding insights


SHARD_METRIC = {
    "replicaSetName": "rs0",
    "dataSizeBytes": 10_000,
    "shardedCollections": 2,
    "cpuUtilization": {"averagePercent": 10.5, "maximumPercent": 20.0},
    "readOperationsPerSecond": {"average": 1.5, "maximum": 3.0},
    "writeOperationsPerSecond": {"average": 2.5, "maximum": 5.0},
    "warnings": [],
}


SHARD_MEASUREMENT = {
    "name": "SYSTEM_CPU",
    "replicaSetName": "rs0",
    "units": "PERCENT",
    "dataPoints": [{"timestamp": NOW, "value": 10.5}],
}


SHARD_MEASUREMENTS = {
    "clusterName": CLUSTER,
    "groupId": GROUP_ID,
    "replicaSetName": "rs0",
    "start": NOW,
    "end": "2026-01-01T01:00:00Z",
    "granularity": "PT1M",
    "measurements": [
        {
            "name": "SYSTEM_CPU",
            "units": "PERCENT",
            "dataPoints": [{"timestamp": NOW, "value": 10.5}],
        }
    ],
}


CLUSTER_MEASUREMENTS = {
    "clusterName": CLUSTER,
    "groupId": GROUP_ID,
    "start": NOW,
    "end": "2026-01-01T01:00:00Z",
    "granularity": "PT1M",
    "measurements": [SHARD_MEASUREMENT],
}


SHARDING_INSIGHTS = {
    "balancerState": "BALANCING",
    "balancingWindow": {"status": "CONFIGURED", "startTime": "22:00", "endTime": "06:00"},
    "configServerStatus": "AVAILABLE",
    "totalShards": 3,
}


def test_sharding_insights_list_shard_metrics(recorder: Recorder) -> None:
    respond(recorder, {"results": [SHARD_METRIC]})
    client = admin_client(recorder)

    result = client.sharding_insights.list_group_cluster_shard_metrics(
        CLUSTER,
        GROUP_ID,
        include_count=True,
    )

    assert isinstance(result, PaginatedShardMetricsResponse)
    assert isinstance(result.results[0], ShardMetricsResponse)
    assert result.results[0].replica_set_name == "rs0"
    assert result.results[0].cpu_utilization.maximum_percent == 20.0
    assert recorder.last.url.path == f"{PREFIX}/shardMetrics"


def test_sharding_insights_get_shard_metric(recorder: Recorder) -> None:
    respond(recorder, SHARD_METRIC)
    client = admin_client(recorder)

    result = client.sharding_insights.get_group_cluster_shard_metric(
        CLUSTER,
        GROUP_ID,
        "rs0",
    )

    assert isinstance(result, ShardMetricsResponse)
    assert result.sharded_collections == 2
    assert recorder.last.url.path == f"{PREFIX}/shardMetrics/rs0"


def test_sharding_insights_get_shard_measurements(recorder: Recorder) -> None:
    respond(recorder, SHARD_MEASUREMENTS)
    client = admin_client(recorder)

    result = client.sharding_insights.get_group_cluster_shard_metric_measurements(
        CLUSTER,
        GROUP_ID,
        "rs0",
        m=["SYSTEM_CPU"],
        granularity="PT1M",
        node_type="PRIMARIES",
    )

    assert isinstance(result, ShardMeasurementsResponse)
    assert result.measurements[0].name == "SYSTEM_CPU"
    assert result.measurements[0].data_points[0].value == 10.5
    assert recorder.last.url.path == f"{PREFIX}/shardMetrics/rs0/measurements"
    params = query_params(recorder)
    assert params["m"] == ["SYSTEM_CPU"]
    assert params["granularity"] == ["PT1M"]
    assert params["nodeType"] == ["PRIMARIES"]


def test_sharding_insights_list_shard_measurements(recorder: Recorder) -> None:
    respond(recorder, CLUSTER_MEASUREMENTS)
    client = admin_client(recorder)

    result = client.sharding_insights.list_group_cluster_shard_metric_measurements(
        CLUSTER,
        GROUP_ID,
        m=["SYSTEM_CPU"],
    )

    assert isinstance(result, ClusterShardMeasurementsResponse)
    assert result.measurements[0].replica_set_name == "rs0"
    assert recorder.last.url.path == f"{PREFIX}/shardMetrics:listMeasurements"


def test_sharding_insights_get_insights(recorder: Recorder) -> None:
    respond(recorder, SHARDING_INSIGHTS)
    client = admin_client(recorder)

    result = client.sharding_insights.get_group_cluster_sharding_insights(CLUSTER, GROUP_ID)

    assert isinstance(result, ShardingInsightsResponse)
    assert result.balancer_state == "BALANCING"
    assert result.balancing_window.status == "CONFIGURED"
    assert result.total_shards == 3
    assert recorder.last.url.path == f"{PREFIX}/shardingInsights"


# --------------------------------------------------------------------------- recommendations


@pytest.mark.parametrize(
    "recommendation, expected_type",
    [
        (
            {"type": "ADD_SHARDS", "triggers": [], "recommendedShardCount": 4},
            ShardingRecommendationAddShards,
        ),
        (
            {"type": "SHARD_COLLECTION", "triggers": [], "namespace": NAMESPACE},
            ShardingRecommendationShardCollection,
        ),
        (
            {"type": "SHARD_CLUSTER", "triggers": []},
            ShardingRecommendationShardCluster,
        ),
    ],
)
def test_sharding_recommendations_get(
    recorder: Recorder,
    recommendation: dict[str, object],
    expected_type: type,
) -> None:
    respond(recorder, {"recommendations": [recommendation]})
    client = admin_client(recorder)

    result = client.sharding_recommendations.get_group_cluster_sharding_recommendations(
        CLUSTER,
        GROUP_ID,
    )

    assert isinstance(result, ShardingRecommendationsResponse)
    assert isinstance(result.recommendations[0], expected_type)
    assert recorder.last.method == "GET"
    assert recorder.last.url.path == f"{PREFIX}/shardingRecommendations"
    assert recorder.last.headers["accept"] == ACCEPT
