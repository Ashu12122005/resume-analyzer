from django.urls import path
from .views import share_via_email, get_share_history

urlpatterns = [
    path('email/', share_via_email),
    path('history/<uuid:resume_id>/', get_share_history),
]