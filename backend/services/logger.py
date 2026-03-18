from .models import ActivityLog


def log_activity(user, action, resume=None, details=None):
    ActivityLog.objects.create(
        user=user if user.is_authenticated else None,
        action=action,
        resume=resume,
        details=details
    )