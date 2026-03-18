from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from resumes.models import Resume
from .services import send_resume_email

from .models import ShareHistory
from services.logger import log_activity   


@api_view(['POST'])
def share_via_email(request):

    resume_id = request.data.get("resume_id")
    email = request.data.get("email")

    if not resume_id or not email:
        return Response({"error": "resume_id and email required"}, status=400)

    try:
        resume = Resume.objects.get(resume_id=resume_id)
    except Resume.DoesNotExist:
        return Response({"error": "Resume not found"}, status=404)

    if not resume.pdf_file:
        return Response({"error": "Generate PDF first"}, status=400)

    password = f"{resume.full_name.split()[0]}-1234"

    # ✅ SAFE USER HANDLING
    user = request.user if request.user.is_authenticated else None

    try:
        send_resume_email(resume, email, password)

        ShareHistory.objects.create(
            resume=resume,
            shared_by=user,   # ✅ FIXED
            recipient_email=email,
            status="SUCCESS"
        )

        log_activity(
            user,
            "SHARE",
            resume,
            f"Resume shared to {email}"
        )

        return Response({
            "message": "Email sent successfully",
            "email": email
        })

    except Exception as e:
        ShareHistory.objects.create(
            resume=resume,
            shared_by=user,   # ✅ FIXED
            recipient_email=email,
            status="FAILED",
            error_message=str(e)
        )

        return Response({
            "error": "Failed to send email",
            "details": str(e)
        }, status=500)


@api_view(['GET'])
def get_share_history(request, resume_id):
    try:

        history = ShareHistory.objects.filter(
            resume__resume_id=resume_id
        ).order_by('-shared_at')

        data = [
            {
                "email": h.recipient_email,
                "status": h.status,
                "time": h.shared_at
            }
            for h in history
        ]

        return Response(data)

    except Exception as e:
        return Response({
            "error": "Failed to fetch history",
            "details": str(e)
        }, status=500)