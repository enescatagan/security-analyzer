from django.contrib import admin

from .models import SecurityLog


@admin.register(SecurityLog)
class SecurityLogAdmin(admin.ModelAdmin):
    list_display = (
        "ip_address",
        "event_type",
        "severity",
        "created_at",
    )

    list_filter = (
        "severity",
        "created_at",
    )

    search_fields = (
        "ip_address",
        "event_type",
    )
