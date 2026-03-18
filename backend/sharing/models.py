from django.db import models
from django.contrib.auth.models import User
from resumes.models import Resume


class ShareHistory(models.Model):
    STATUS_CHOICES = (
        ('SUCCESS', 'Success'),
        ('FAILED', 'Failed'),
    )

    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    shared_by = models.ForeignKey(User, null=True, on_delete=models.SET_NULL)
    recipient_email = models.EmailField()
    shared_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)
    error_message = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"{self.resume} → {self.recipient_email} ({self.status})"