"""
This module contains the models for safety incidents.
"""

from django.db import models

# Create your models here.

class SafetyIncident(models.Model):
    incident_date = models.DateField()
    description = models.TextField()
    actions_taken = models.TextField()
    incident_status = models.CharField(max_length=50)
    reported_by = models.ForeignKey('users.User', on_delete=models.CASCADE, related_name='safety_incidents')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.incident_date} - {self.incident_status}"

