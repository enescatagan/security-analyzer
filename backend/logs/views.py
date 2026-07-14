from rest_framework import generics

from .models import SecurityLog
from .serializers import SecurityLogSerializer
from .elastic import index_security_log


class SecurityLogListCreateAPIView(generics.ListCreateAPIView):
    """
    API endpoint for listing
    and creating security logs.
    """

    queryset = SecurityLog.objects.all()

    serializer_class = SecurityLogSerializer

    def perform_create(self, serializer):
        """
        Save log to database
        and index it into Elasticsearch.
        """

        log = serializer.save()

        index_security_log(
            {
                "ip_address": log.ip_address,
                "event_type": log.event_type,
                "severity": log.severity,
                "created_at": log.created_at.isoformat(),
            }
        )
