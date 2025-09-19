from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser
from django.contrib.auth import get_user_model
from equipment.models import Equipment
from projects.models import Project
from incidents.models import Incident
from inventory.models import Inventory
from operations.models import OperationRecord, MaintenanceRecord

User = get_user_model()

class DashboardSummary(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        return Response({
            "users": User.objects.count(),
            "project_managers": User.objects.filter(role='project_manager').count(),
            "safety_officers": User.objects.filter(role='safety_officer').count(),
            "inventory_managers": User.objects.filter(role='inventory_manager').count(),
            "accounts_managers": User.objects.filter(role='accounts_manager').count(),
            "equipment_managers": User.objects.filter(role='equipment_manager').count(),
            "equipments": Equipment.objects.count(),
            "projects": Project.objects.count(),
            "incidents": Incident.objects.count(),
            "inventory": Inventory.objects.count(),
            "operation_records": OperationRecord.objects.count(),
            "maintenance_records": MaintenanceRecord.objects.count()
        })
