from django.urls import path
from .views import generate_pdf, protect_pdf_view, download_pdf


urlpatterns = [

    path('generate/<uuid:resume_id>/', generate_pdf),
    path('protect/<uuid:resume_id>/', protect_pdf_view),
    path('download/<uuid:resume_id>/', download_pdf),


]


