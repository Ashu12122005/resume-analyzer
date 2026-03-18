from django.urls import path
from .views import get_activity_logs

urlpatterns = [
    path('activity/', get_activity_logs),
]