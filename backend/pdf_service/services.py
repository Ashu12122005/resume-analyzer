import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from django.conf import settings
from PyPDF2 import PdfReader, PdfWriter



def generate_resume_pdf(resume):

    file_name = f"resume_{resume.resume_id}.pdf"

    file_path = os.path.join(settings.MEDIA_ROOT, "resumes", file_name)

    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    p = canvas.Canvas(file_path, pagesize=letter)

    y = 750

    # Personal Info
    p.setFont("Helvetica-Bold", 16)
    p.drawString(100, y, resume.full_name)

    y -= 30
    p.setFont("Helvetica", 12)
    p.drawString(100, y, f"Email: {resume.email}")

    y -= 20
    p.drawString(100, y, f"Phone: {resume.phone}")

    # Professional Summary
    y -= 40
    p.setFont("Helvetica-Bold", 14)
    p.drawString(100, y, "Professional Summary")

    y -= 20
    p.setFont("Helvetica", 12)
    p.drawString(100, y, resume.professional_summary)

    # Skills
    y -= 40
    p.setFont("Helvetica-Bold", 14)
    p.drawString(100, y, "Skills")

    y -= 20
    p.setFont("Helvetica", 12)

    for skill in resume.skills.all():
        p.drawString(120, y, f"- {skill.skill_name}")
        y -= 20

    # Education
    y -= 20
    p.setFont("Helvetica-Bold", 14)
    p.drawString(100, y, "Education")

    y -= 20
    p.setFont("Helvetica", 12)

    for edu in resume.educations.all():
        p.drawString(120, y, f"{edu.degree} - {edu.institution} ({edu.year})")
        y -= 20

    # Projects
    y -= 20
    p.setFont("Helvetica-Bold", 14)
    p.drawString(100, y, "Projects")

    y -= 20
    p.setFont("Helvetica", 12)

    for project in resume.projects.all():
        p.drawString(120, y, f"{project.title}: {project.description}")
        y -= 20

    # Experience
    y -= 20
    p.setFont("Helvetica-Bold", 14)
    p.drawString(100, y, "Experience")

    y -= 20
    p.setFont("Helvetica", 12)

    for exp in resume.experiences.all():
        p.drawString(120, y, f"{exp.role} at {exp.company} ({exp.duration})")
        y -= 20

    p.showPage()
    p.save()

    return f"resumes/{file_name}"


def protect_pdf(resume):

    input_path = os.path.join(settings.MEDIA_ROOT, resume.pdf_file.name)

    file_name = f"protected_{resume.resume_id}.pdf"
    output_path = os.path.join(settings.MEDIA_ROOT, "resumes", file_name)

    reader = PdfReader(input_path)
    writer = PdfWriter()

    for page in reader.pages:
        writer.add_page(page)

    password = f"{resume.full_name.split()[0]}-1234"

    # 🔐 IMPORTANT LINE
    writer.encrypt(user_password=password)

    with open(output_path, "wb") as f:
        writer.write(f)

    return f"resumes/{file_name}", password