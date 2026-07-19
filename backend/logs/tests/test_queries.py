"""
Unit tests for Elasticsearch query builders.
"""

from logs.queries import build_search_query


def test_build_search_query_returns_match_all_when_no_filters_are_provided():
    """
    The query builder should return a match_all query
    when no filters are provided.
    """

    query = build_search_query()

    assert query == {
        "match_all": {},
    }


def test_build_search_query_filters_by_severity():
    """
    The query builder should return a match query
    when a severity filter is provided.
    """

    query = build_search_query(
        severity="critical",
    )

    assert query == {
        "match": {
            "severity": "critical",
        }
    }
