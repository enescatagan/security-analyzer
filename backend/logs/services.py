"""
Business services for security log management.

This module contains application services responsible for
processing security logs and coordinating interactions
between Django models and Elasticsearch.
"""

from .elastic import index_security_log
from .models import SecurityLog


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
