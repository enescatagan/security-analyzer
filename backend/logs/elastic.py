"""
Elasticsearch adapter for indexing and searching security logs.
"""

from typing import Any

from django.conf import settings
from elasticsearch import Elasticsearch
from elasticsearch.exceptions import ConnectionError as ESConnectionError

from .exceptions import ElasticsearchUnavailableError, SecurityLogIndexError

# Elasticsearch connection client
client = Elasticsearch(settings.ELASTICSEARCH_URL)


def index_security_log(
    log_data: dict[str, Any],
) -> dict[str, Any]:
    """
    Index security log data into Elasticsearch.
    """

    try:
        response = client.index(
            index="security-logs",
            document=log_data,
        )
        return response
    except ESConnectionError as exc:
        raise ElasticsearchUnavailableError(
            "Failed to connect to Elasticsearch."
        ) from exc
    except Exception as exc:
        raise SecurityLogIndexError("Failed to index security log.") from exc


def search_security_logs(
    search_request: dict[str, Any],
):
    """
    Execute a search request against the
    security-logs index.

    Args:
        search_request:
            Elasticsearch search request.

    Returns:
        Raw Elasticsearch search response.
    """

    try:
        return client.search(
            index="security-logs",
            **search_request,
        )
    except ESConnectionError as exc:
        raise ElasticsearchUnavailableError(
            "Failed to connect to Elasticsearch."
        ) from exc
    except Exception as exc:
        raise SecurityLogIndexError("Failed to search security logs.") from exc
