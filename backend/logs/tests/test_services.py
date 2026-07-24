"""
Unit tests for the service layer.
"""

from datetime import UTC, datetime
from unittest.mock import patch

import pytest

from logs.exceptions import ElasticsearchUnavailableError
from logs.models import SecurityLog
from logs.search_filters import SearchFilters
from logs.services import index_log, search_logs


@patch("logs.services.index_security_log")
def test_index_log_sends_expected_document_to_elasticsearch(mock_index_security_log):
    """
    The service should build the correct document and
    send it to Elasticsearch.
    """

    # Arrange
    log = SecurityLog(
        ip_address="192.168.1.100",
        event_type="failed_login",
        severity="high",
        created_at=datetime(2026, 7, 19, 12, 0, tzinfo=UTC),
    )

    # Act
    index_log(log)

    # Assert
    mock_index_security_log.assert_called_once_with(
        {
            "ip_address": "192.168.1.100",
            "event_type": "failed_login",
            "severity": "high",
            "created_at": "2026-07-19T12:00:00+00:00",
        }
    )


@patch("logs.services.index_security_log")
def test_index_log_raises_exception_when_elasticsearch_is_unavailable(
    mock_index_security_log,
):
    """
    The service should re-raise the exception when Elasticsearch
    is unavailable.
    """

    # Arrange
    log = SecurityLog(
        ip_address="192.168.1.100",
        event_type="failed_login",
        severity="high",
        created_at=datetime(2026, 7, 19, 12, 0, tzinfo=UTC),
    )

    mock_index_security_log.side_effect = ElasticsearchUnavailableError()

    # Act / Assert
    with pytest.raises(ElasticsearchUnavailableError):
        index_log(log)


@patch("logs.services.search_security_logs")
def test_search_logs_returns_search_results(
    mock_search_security_logs,
):
    """
    The service should return search results from Elasticsearch.
    """

    # Arrange
    mock_search_security_logs.return_value = {
        "hits": {
            "total": {
                "value": 1,
                "relation": "eq",
            },
            "hits": [
                {
                    "_source": {
                        "ip_address": "10.0.0.1",
                        "event_type": "failed_login",
                        "severity": "high",
                        "created_at": "2026-07-19T12:00:00+00:00",
                    }
                }
            ],
        }
    }

    # Act
    results = search_logs(
        SearchFilters(
            severity="high",
        )
    )

    # Assert
    mock_search_security_logs.assert_called_once_with(
        {
            "query": {
                "bool": {
                    "must": [
                        {
                            "match": {
                                "severity": "high",
                            }
                        }
                    ]
                }
            },
            "sort": [
                {
                    "created_at": {
                        "order": "desc",
                    }
                }
            ],
            "from": 0,
            "size": 20,
        }
    )

    assert results == {
        "results": [
            {
                "ip_address": "10.0.0.1",
                "event_type": "failed_login",
                "severity": "high",
                "created_at": "2026-07-19T12:00:00+00:00",
            }
        ],
        "pagination": {
            "page": 1,
            "page_size": 20,
            "total": 1,
        },
    }


@patch("logs.services.search_security_logs")
def test_search_logs_sorts_by_severity(
    mock_search_security_logs,
):
    """
    The service should build a search request that sorts by severity.
    """

    mock_search_security_logs.return_value = {
        "hits": {
            "hits": [],
            "total": {
                "value": 0,
            },
        }
    }

    search_logs(
        SearchFilters(
            sort="severity",
        )
    )

    search_request = mock_search_security_logs.call_args.args[0]

    assert search_request["sort"] == [
        {
            "severity.keyword": {
                "order": "asc",
            }
        }
    ]
