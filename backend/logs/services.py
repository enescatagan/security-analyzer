"""
Business services for indexing and searching security logs.

This module contains application services responsible for
processing security logs and coordinating interactions
between Django models and Elasticsearch.
"""

import logging
from typing import Any

from .elastic import index_security_log, search_security_logs
from .exceptions import ElasticsearchUnavailableError, SecurityLogIndexError
from .models import SecurityLog
from .queries import build_search_query

logger = logging.getLogger(__name__)


def index_log(log: SecurityLog) -> None:
    """
    Index a security log into Elasticsearch.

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

    logger.info(
        "Starting Elasticsearch indexing for security log. Event type=%s, Severity=%s",
        log.event_type,
        log.severity,
    )

    try:
        index_security_log(document)
    except ElasticsearchUnavailableError:
        logger.warning(
            "Elasticsearch is unavailable while indexing security log. "
            "Event type=%s, Severity=%s",
            log.event_type,
            log.severity,
        )
        raise
    except SecurityLogIndexError:
        logger.error(
            "Failed to index security log. Event type=%s, Severity=%s",
            log.event_type,
            log.severity,
        )
        raise

    logger.info(
        "Security log indexed successfully. Event type=%s, Severity=%s",
        log.event_type,
        log.severity,
    )


def search_logs(
    severity: str | None = None,
    event_type: str | None = None,
    date_from: str | None = None,
    date_to: str | None = None,
) -> list[dict[str, Any]]:
    """
    Search security logs stored in Elasticsearch.

    Args:
        severity:
            Optional severity filter.

        event_type:
            Optional event type filter.

        date_from:
            Optional lower bound for the creation timestamp.

        date_to:
            Optional upper bound for the creation timestamp.

    Returns:
        A list of matching log documents.
    """

    query = build_search_query(
        severity=severity,
        event_type=event_type,
        date_from=date_from,
        date_to=date_to,
    )

    logger.info(
        (
            "Searching security logs in Elasticsearch. "
            "Severity=%s, Event type=%s, Date from=%s, Date to=%s"
        ),
        severity,
        event_type,
        date_from,
        date_to,
    )

    try:
        result = search_security_logs(query)
    except ElasticsearchUnavailableError:
        logger.warning(
            "Elasticsearch is unavailable while searching security logs. Severity=%s",
            severity,
        )
        raise

    logger.info(
        "Security log search completed successfully. Returned %d result(s).",
        len(result["hits"]["hits"]),
    )

    return [hit["_source"] for hit in result["hits"]["hits"]]
