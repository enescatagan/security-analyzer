"""
Business services for security log management.

This module contains application services responsible for
processing security logs and coordinating interactions
between Django models and Elasticsearch.
"""

from typing import Any

from .elastic import index_security_log, search_security_logs
from .models import SecurityLog
from .queries import build_search_query


def index_log(log: SecurityLog) -> None:
    """
    Index a SecurityLog instance into Elasticsearch.

    Args:
        log:
            A SecurityLog model instance.
    """

    document = {
        "ip_address": log.ip_address,
        "event_type": log.event_type,
        "severity": log.severity,
        "created_at": log.created_at.isoformat(),
    }

    index_security_log(document)


def search_logs(
    severity: str | None = None,
) -> list[dict[str, Any]]:
    """
    Search security logs stored in Elasticsearch.

    Args:
        severity:
            Optional severity filter.

    Returns:
        A list of matching log documents.
    """

    query = build_search_query(
        severity=severity,
    )

    result = search_security_logs(query)

    return [hit["_source"] for hit in result["hits"]["hits"]]
