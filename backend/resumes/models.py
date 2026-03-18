from django.db import models
import uuid


# Create your models here.

class Resume(models.Model):

    resume_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)

    full_name = models.CharField(max_length=200)

    email = models.EmailField()

    phone = models.CharField(max_length=15)

    professional_summary = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    download_count = models.IntegerField(default=0)

    pdf_file = models.FileField(upload_to='resumes/', null=True, blank=True)

    expiry_time = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.full_name


class Education(models.Model):

    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='educations')

    degree = models.CharField(max_length=200)

    institution = models.CharField(max_length=200)

    year = models.CharField(max_length=10)

    def __str__(self):
        return self.degree

class Skill(models.Model):

    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='skills')

    skill_name = models.CharField(max_length=100)

    def __str__(self):
        return self.skill_name


class Project(models.Model):

    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='projects')

    title = models.CharField(max_length=200)

    description = models.TextField()

    def __str__(self):
        return self.title

class Experience(models.Model):

    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='experiences')

    company = models.CharField(max_length=200)

    role = models.CharField(max_length=200)

    duration = models.CharField(max_length=100)

    description = models.TextField()

    def __str__(self):
        return self.company