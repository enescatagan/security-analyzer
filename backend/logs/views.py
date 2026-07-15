from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import SecurityLog
from .serializers import SecurityLogSerializer
from .elastic import index_security_log, search_security_logs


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


class SecurityLogSearchAPIView(APIView):
    """
    Search security logs stored in Elasticsearch.
    """

    def get(self, request):
        severity = request.query_params.get("severity")

        if not severity:
            return Response(
                {"error": "severity parameter is required"},
                status=400,
            )

        query = {"match": {"severity": severity}}

        result = search_security_logs(query)

        hits = [hit["_source"] for hit in result["hits"]["hits"]]

        return Response(hits)
