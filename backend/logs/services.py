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
from .search_filters import SearchFilters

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
    filters: SearchFilters,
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

    query = build_search_query(filters)

    offset = (filters.page - 1) * filters.page_size

    SORT_FIELDS = {
        "created_at": "created_at",
        "severity": "severity.keyword",
        "event_type": "event_type.keyword",
    }

    sort_name = filters.sort.lstrip("-")
    sort_field = SORT_FIELDS[sort_name]
    sort_order = "desc" if filters.sort.startswith("-") else "asc"

    search_request = {
        "query": query,
        "sort": [
            {
                sort_field: {
                    "order": sort_order,
                }
            }
        ],
        "from": offset,
        "size": filters.page_size,
    }

    logger.info(
        (
            "Searching security logs in Elasticsearch. "
            "Severity=%s, Event type=%s, Date from=%s, Date to=%s"
        ),
        filters.severity,
        filters.event_type,
        filters.date_from,
        filters.date_to,
    )

    try:
        logger.info("Search request: %s", search_request)
        result = search_security_logs(search_request)
    except ElasticsearchUnavailableError:
        logger.warning(
            "Elasticsearch is unavailable while searching security logs. Severity=%s",
            filters.severity,
        )
        raise

    logger.info(
        "Security log search completed successfully. Returned %d result(s).",
        len(result["hits"]["hits"]),
    )

    hits = result["hits"]["hits"]

    total = result["hits"]["total"]["value"]

    return {
        "results": [hit["_source"] for hit in hits],
        "pagination": {
            "page": filters.page,
            "page_size": filters.page_size,
            "total": total,
        },
    }
