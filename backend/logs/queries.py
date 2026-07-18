"""
Elasticsearch Query DSL builders.

This module contains reusable functions for constructing
Elasticsearch search queries.
"""

from typing import Any


def build_search_query(
    severity: str | None = None,
) -> dict[str, Any]:
    """
    Build an Elasticsearch search query.

    Args:
        severity:
            Filter logs by severity level.

    Returns:
        Elasticsearch Query DSL dictionary.
    """

    if severity:
        return {
            "match": {
                "severity": severity,
            }
        }

    return {"match_all": {}}
