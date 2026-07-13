from django.shortcuts import render

from rest_framework import generics

from .models import SecurityLog
from .serializers import SecurityLogSerializer


class SecurityLogListCreateAPIView(generics.ListCreateAPIView):
    """
    API endpoint for listing existing logs
    and creating new security logs.
    """

    queryset = SecurityLog.objects.all()

    serializer_class = SecurityLogSerializer
