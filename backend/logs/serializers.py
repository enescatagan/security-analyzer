from rest_framework import serializers

from .models import SecurityLog


class SecurityLogSerializer(serializers.ModelSerializer):
    """
    Serializer for converting SecurityLog objects
    to JSON and validating incoming data.
    """

    class Meta:
        model = SecurityLog

        fields = [
            "id",
            "ip_address",
            "event_type",
            "severity",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
        ]

    def validate_event_type(self, value):
        """
        Ensure event type is not empty.
        """

        if not value.strip():
            raise serializers.ValidationError("Event type cannot be empty.")

        return value
