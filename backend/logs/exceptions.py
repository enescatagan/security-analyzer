"""
Custom exceptions used by the security log services.
"""


class ElasticsearchUnavailableError(Exception):
    """Raised when Elasticsearch cannot be reached."""


class SecurityLogIndexError(Exception):
    """Raised when indexing a security log fails."""
