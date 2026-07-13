from django.db import models


class SecurityLog(models.Model):
    SEVERITY_CHOICES = [
        ("low", "Low"),
        ("medium", "Medium"),
        ("high", "High"),
        ("critical", "Critical"),
    ]

    ip_address = models.GenericIPAddressField()

    event_type = models.CharField(max_length=100)

    severity = models.CharField(max_length=20, choices=SEVERITY_CHOICES)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.ip_address} - {self.event_type}"
