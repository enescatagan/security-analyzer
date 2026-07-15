from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import SecurityLog
from .serializers import SecurityLogSerializer
from .elastic import search_security_logs
from .services import index_log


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

        if not severity:
            return Response(
                {"error": "severity parameter is required"},
                status=400,
            )

        query = {"match": {"severity": severity}}

        result = search_security_logs(query)

        hits = [hit["_source"] for hit in result["hits"]["hits"]]

        return Response(hits)
