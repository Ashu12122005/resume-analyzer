from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.utils import timezone
from datetime import timedelta
from resumes.models import Resume
from .services import generate_resume_pdf
from .services import protect_pdf

from django.http import FileResponse
import os
from django.conf import settings



@api_view(['GET'])
def generate_pdf(request, resume_id):

    try:
        resume = Resume.objects.get(resume_id=resume_id)
    except Resume.DoesNotExist:
        return Response({"error": "Resume not found"}, status=404)

    pdf_path = generate_resume_pdf(resume)

    # save generated file path
    resume.pdf_file = pdf_path

    # set expiry time (24 hours)
    resume.expiry_time = timezone.now() + timedelta(hours=24)

    resume.save()

    return Response({
        "message": "PDF generated successfully",
        "resume_id": str(resume.resume_id),
        "pdf_file": resume.pdf_file.url,
        "expires_at": resume.expiry_time
    })




@api_view(['POST'])
def protect_pdf_view(request, resume_id):

    try:
        resume = Resume.objects.get(resume_id=resume_id)
    except Resume.DoesNotExist:
        return Response({"error": "Resume not found"}, status=404)

    if not resume.pdf_file:
        return Response({"error": "Generate PDF first"}, status=400)

    protected_path, password = protect_pdf(resume)

    resume.pdf_file = protected_path
    resume.save()

    return Response({
        "message": "PDF protected successfully",
        "password": password,
        "pdf_file": resume.pdf_file.url
    })




@api_view(['GET'])
def download_pdf(request, resume_id):

    try:
        resume = Resume.objects.get(resume_id=resume_id)
    except Resume.DoesNotExist:
        return Response({"error": "Resume not found"}, status=404)

    # ❌ No PDF generated
    if not resume.pdf_file:
        return Response({"error": "PDF not generated"}, status=400)

    # ❌ Expired
    if resume.expiry_time and timezone.now() > resume.expiry_time:
        return Response({
            "error": "This resume link has expired. Please generate again."
        }, status=400)

    # Increment download count
    resume.download_count += 1
    resume.save()

    file_path = os.path.join(settings.MEDIA_ROOT, resume.pdf_file.name)

    return FileResponse(open(file_path, 'rb'), as_attachment=True)