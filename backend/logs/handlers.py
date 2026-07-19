"""
Global exception handlers for the security log application.
"""

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import exception_handler

from .exceptions import (
    ElasticsearchUnavailableError,
    SecurityLogIndexError,
)


def custom_exception_handler(exc, context):
    """
    Handle application-specific exceptions and return
    standardized API responses.
    """

    response = exception_handler(exc, context)

    if response is not None:
        return response

    if isinstance(exc, ElasticsearchUnavailableError):
        return Response(
            {
                "success": False,
                "error": {
                    "code": "elasticsearch_unavailable",
                    "message": "Elasticsearch is currently unavailable.",
                },
            },
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )

    if isinstance(exc, SecurityLogIndexError):
        return Response(
            {
                "success": False,
                "error": {
                    "code": "security_log_error",
                    "message": "Failed to process security log.",
                },
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

    return Response(
        {
            "success": False,
            "error": {
                "code": "internal_server_error",
                "message": "An unexpected error occurred.",
            },
        },
        status=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )
