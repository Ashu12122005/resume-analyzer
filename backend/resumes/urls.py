from django.urls import path
from . import views

urlpatterns = [

    path('resumes/create/', views.create_resume),
    path('resumes/all/', views.get_resumes),

    path('resumes/<uuid:resume_id>/', views.get_resume),
    path('resumes/<uuid:resume_id>/update/', views.update_resume),
    path('resumes/<uuid:resume_id>/delete/', views.delete_resume),
]