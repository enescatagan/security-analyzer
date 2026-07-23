from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import SecurityLog
from .serializers import SecurityLogSerializer
from .services import index_log, search_logs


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

        index_log(log)


class SecurityLogSearchAPIView(APIView):
    """
    Search security logs stored in Elasticsearch.
    """

    def get(self, request):
        severity = request.query_params.get("severity")
        event_type = request.query_params.get("event_type")
        date_from = request.query_params.get("date_from")
        date_to = request.query_params.get("date_to")

        results = search_logs(
            severity=severity,
            event_type=event_type,
            date_from=date_from,
            date_to=date_to,
        )

        return Response(results)
