"""
Unit tests for Elasticsearch query builders.
"""

from logs.queries import build_search_query
from logs.search_filters import SearchFilters


def test_build_search_query_returns_match_all_when_no_filters_are_provided():
    """
    The query builder should return a match_all query
    when no filters are provided.
    """

    query = build_search_query(
        SearchFilters(),
    )

    assert query == {
        "match_all": {},
    }


def test_build_search_query_filters_by_severity():
    """
    The query builder should return a match query
    when a severity filter is provided.
    """

    query = build_search_query(
        SearchFilters(
            severity="critical",
        )
    )

    assert query == {
        "bool": {
            "must": [
                {
                    "match": {
                        "severity": "critical",
                    }
                }
            ]
        }
    }
