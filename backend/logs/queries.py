"""
Elasticsearch Query DSL builders.

This module contains reusable functions for constructing
Elasticsearch search queries.
"""

from typing import Any

from .search_filters import SearchFilters


def build_search_query(
    search_filters: SearchFilters,
) -> dict[str, Any]:
    """
    Build an Elasticsearch search query.

    Args:
        search_filters:
            Validated search filters used to build the Elasticsearch query.

    Returns:
        Elasticsearch Query DSL dictionary.
    """

    must_clauses: list[dict[str, Any]] = []

    if search_filters.severity:
        must_clauses.append(
            {
                "match": {
                    "severity": search_filters.severity,
                }
            }
        )

    if search_filters.event_type:
        must_clauses.append(
            {
                "match": {
                    "event_type": search_filters.event_type,
                }
            }
        )

    date_filter: dict[str, str] = {}

    if search_filters.date_from:
        date_filter["gte"] = search_filters.date_from.isoformat()

    if search_filters.date_to:
        date_filter["lte"] = search_filters.date_to.isoformat()

    if date_filter:
        must_clauses.append(
            {
                "range": {
                    "created_at": date_filter,
                }
            }
        )

    query: dict[str, Any]

    if not must_clauses:
        query = {
            "match_all": {},
        }
    else:
        query = {"bool": {"must": must_clauses}}

    return query
