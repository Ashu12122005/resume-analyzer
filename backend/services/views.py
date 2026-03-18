from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import ActivityLog

# Create your views here.


@api_view(['GET'])
def get_activity_logs(request):
    logs = ActivityLog.objects.filter(user=request.user).order_by('-timestamp')

    return Response([
        {
            "action": log.action,
            "resume_id": log.resume.id if log.resume else None,
            "details": log.details,
            "time": log.timestamp
        } for log in logs
    ])