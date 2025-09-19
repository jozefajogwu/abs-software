from django.urls import path
from .views import DashboardSummary

urlpatterns = [
    path('summary/', DashboardSummary.as_view(), name='dashboard-summary'),
]
