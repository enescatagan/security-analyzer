"""
Serializers for validating search query parameters.
"""

from rest_framework import serializers


class SearchQuerySerializer(serializers.Serializer):
    """
    Validate query parameters used for searching security logs.
    """

    severity = serializers.CharField(
        required=False,
    )

    event_type = serializers.CharField(
        required=False,
    )

    date_from = serializers.DateTimeField(
        required=False,
    )

    date_to = serializers.DateTimeField(
        required=False,
    )
