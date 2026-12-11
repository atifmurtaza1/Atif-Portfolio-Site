import os
import uuid


def _random_name(folder, filename):
    """Store uploads under a random name so user-supplied filenames are never trusted."""
    ext = os.path.splitext(filename)[1].lower()
    return f"{folder}/{uuid.uuid4().hex}{ext}"


def profile_photo_path(instance, filename):
    return _random_name("profile", filename)


def project_image_path(instance, filename):
    return _random_name("projects", filename)


def resume_file_path(instance, filename):
    return _random_name("resume", filename)
