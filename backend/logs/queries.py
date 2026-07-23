"""
Elasticsearch Query DSL builders.

This module contains reusable functions for constructing
Elasticsearch search queries.
"""

from typing import Any


def build_search_query(
    severity: str | None = None,
    event_type: str | None = None,
    date_from: str | None = None,
    date_to: str | None = None,
) -> dict[str, Any]:
    """
    Build an Elasticsearch search query.

    Args:
        severity:
            Filter logs by severity level.

        event_type:
            Filter logs by event type.

        date_from:
            Return logs created on or after this timestamp.

        date_to:
            Return logs created on or before this timestamp.

    Returns:
        Elasticsearch Query DSL dictionary.
    """

    filters = []

    if severity:
        filters.append(
            {
                "match": {
                    "severity": severity,
                }
            }
        )

    if event_type:
        filters.append(
            {
                "match": {
                    "event_type": event_type,
                }
            }
        )

    date_filter: dict[str, str] = {}

    if date_from:
        date_filter["gte"] = date_from

    if date_to:
        date_filter["lte"] = date_to

    if date_filter:
        filters.append(
            {
                "range": {
                    "created_at": date_filter,
                }
            }
        )

    if not filters:
        return {
            "match_all": {},
        }

    return {
        "bool": {
            "must": filters,
        }
    }
