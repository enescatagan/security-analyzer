"""
Elasticsearch Query DSL builders.

This module contains reusable functions for constructing
Elasticsearch search queries.
"""

from typing import Any


def build_search_query(
    severity: str | None = None,
    event_type: str | None = None,
) -> dict[str, Any]:
    """
    Build an Elasticsearch search query.

    Args:
        severity:
            Filter logs by severity level.

        event_type:
            Filter logs by event type.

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

    if not filters:
        return {
            "match_all": {},
        }

    return {
        "bool": {
            "must": filters,
        }
    }
