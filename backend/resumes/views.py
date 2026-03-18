from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Resume
from .serializers import ResumeSerializer


# GET ALL RESUMES
@api_view(['GET'])
def get_resumes(request):

    resumes = Resume.objects.all()
    serializer = ResumeSerializer(resumes, many=True)

    return Response(serializer.data)


# CREATE RESUME
@api_view(['POST'])
def create_resume(request):

    serializer = ResumeSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# GET SINGLE RESUME (UUID)
@api_view(['GET'])
def get_resume(request, resume_id):

    resume = get_object_or_404(Resume, resume_id=resume_id)
    serializer = ResumeSerializer(resume)

    return Response(serializer.data)


# UPDATE RESUME (UUID)
@api_view(['PUT'])
def update_resume(request, resume_id):

    resume = get_object_or_404(Resume, resume_id=resume_id)

    serializer = ResumeSerializer(resume, data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# DELETE RESUME (UUID)
@api_view(['DELETE'])
def delete_resume(request, resume_id):

    resume = get_object_or_404(Resume, resume_id=resume_id)
    resume.delete()

    return Response({"message": "Resume deleted successfully"})