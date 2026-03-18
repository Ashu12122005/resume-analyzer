import os
from django.conf import settings
from django.core.mail import EmailMessage


def send_resume_email(resume, recipient_email, password):

    try:
        # 📁 Step 1: Get file path
        file_path = os.path.join(settings.MEDIA_ROOT, str(resume.pdf_file))

        print("DEBUG FILE PATH:", file_path)

        if not os.path.exists(file_path):
            print("❌ File not found!")
            return False

        # 📧 Step 2: Email content
        subject = "Your Resume (Password Protected)"
        message = f"""
Hello,

Please find attached your password-protected resume.

Password: {password}
"""

        # 📤 Step 3: Send email
        email = EmailMessage(
            subject=subject,
            body=message,
            from_email=settings.EMAIL_HOST_USER,
            to=[recipient_email],
        )

        # ✅ IMPORTANT: Attach existing protected file
        email.attach_file(file_path)

        email.send()

        print("✅ Email sent successfully")

        return True

    except Exception as e:
        print("❌ ERROR:", str(e))
        return False