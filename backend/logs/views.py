from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import SecurityLog
from .search_serilizers import SearchQuerySerializer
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
        serializer = SearchQuerySerializer(
            data=request.query_params,
        )

        serializer.is_valid(
            raise_exception=True,
        )

        filters = serializer.validated_data

        results = search_logs(
            severity=filters.get("severity"),
            event_type=filters.get("event_type"),
            date_from=filters.get("date_from"),
            date_to=filters.get("date_to"),
        )

        return Response(results)
