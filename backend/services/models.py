from django.db import models
from django.contrib.auth.models import User
from resumes.models import Resume

# Create your models here.



class ActivityLog(models.Model):
    ACTION_CHOICES = (
        ('CREATE', 'Create'),
        ('UPDATE', 'Update'),
        ('DELETE', 'Delete'),
        ('DOWNLOAD', 'Download'),
        ('SHARE', 'Share'),
    )

    user = models.ForeignKey(User, null=True, on_delete=models.SET_NULL)
    resume = models.ForeignKey(Resume, null=True, blank=True, on_delete=models.CASCADE)
    action = models.CharField(max_length=10, choices=ACTION_CHOICES)
    timestamp = models.DateTimeField(auto_now_add=True)
    details = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"{self.user} - {self.action}"