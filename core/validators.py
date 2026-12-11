from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator

MAX_IMAGE_BYTES = 3 * 1024 * 1024
MAX_PDF_BYTES = 5 * 1024 * 1024

image_extension_validator = FileExtensionValidator(["jpg", "jpeg", "png", "webp"])
pdf_extension_validator = FileExtensionValidator(["pdf"])


def validate_image_size(file):
    if file.size > MAX_IMAGE_BYTES:
        raise ValidationError("Image is too large. Maximum size is 3 MB.")


def validate_pdf_file(file):
    """Check size and the PDF signature, not just the file extension."""
    if file.size > MAX_PDF_BYTES:
        raise ValidationError("PDF is too large. Maximum size is 5 MB.")
    position = file.tell()
    header = file.read(5)
    file.seek(position)
    if header != b"%PDF-":
        raise ValidationError("This file is not a valid PDF.")
