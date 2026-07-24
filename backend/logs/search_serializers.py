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

    page = serializers.IntegerField(
        required=False,
        min_value=1,
        default=1,
    )

    page_size = serializers.IntegerField(
        required=False,
        min_value=1,
        max_value=100,
        default=20,
    )

    sort = serializers.ChoiceField(
        choices=[
            "created_at",
            "-created_at",
            "severity",
            "-severity",
            "event_type",
            "-event_type",
        ],
        required=False,
        default="-created_at",
    )
