from django.db import models

from core.utils import resume_file_path
from core.validators import pdf_extension_validator, validate_pdf_file


class Resume(models.Model):
    """Upload a new PDF here. The newest active resume is the one visitors get."""

    title = models.CharField(max_length=100, default="Resume")
    file = models.FileField(
        upload_to=resume_file_path,
        validators=[pdf_extension_validator, validate_pdf_file],
        help_text="PDF only, max 5 MB.",
    )
    is_active = models.BooleanField(default=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-uploaded_at"]

    def __str__(self):
        return f"{self.title} ({self.uploaded_at:%Y-%m-%d})"
