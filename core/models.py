from django.db import models

from .utils import profile_photo_path
from .validators import image_extension_validator, validate_image_size


class Profile(models.Model):
    """Personal information. Only one row is needed."""

    full_name = models.CharField(max_length=100, default="Atif Murtaza")
    headline = models.CharField(max_length=150, default="Python/Django Backend Developer")
    intro = models.TextField(help_text="Short introduction shown on the home page.")
    bio = models.TextField(blank=True, help_text="Professional biography for the About page.")
    technical_background = models.TextField(blank=True)
    career_interests = models.TextField(blank=True)
    personal_intro = models.TextField(blank=True)
    photo = models.ImageField(
        upload_to=profile_photo_path,
        blank=True,
        validators=[image_extension_validator, validate_image_size],
        help_text="JPG, PNG or WebP, max 3 MB.",
    )
    email = models.EmailField(blank=True)
    location = models.CharField(max_length=100, blank=True)

    class Meta:
        verbose_name = "Personal information"
        verbose_name_plural = "Personal information"

    def __str__(self):
        return self.full_name


class SocialLink(models.Model):
    PLATFORMS = [
        ("github", "GitHub"),
        ("linkedin", "LinkedIn"),
        ("twitter", "X / Twitter"),
        ("website", "Website"),
    ]
    ICONS = {
        "github": "fa-brands fa-github",
        "linkedin": "fa-brands fa-linkedin",
        "twitter": "fa-brands fa-x-twitter",
        "website": "fa-solid fa-globe",
    }

    platform = models.CharField(max_length=20, choices=PLATFORMS)
    url = models.URLField(help_text="Full address, e.g. https://github.com/your-username")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "platform"]

    def __str__(self):
        return self.get_platform_display()

    @property
    def icon(self):
        return self.ICONS.get(self.platform, "fa-solid fa-link")


class Skill(models.Model):
    CATEGORIES = [
        ("backend", "Backend"),
        ("database", "Databases"),
        ("frontend", "Frontend"),
        ("tools", "Tools"),
    ]

    name = models.CharField(max_length=60)
    category = models.CharField(max_length=20, choices=CATEGORIES, default="backend")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["category", "order", "name"]

    def __str__(self):
        return self.name


class Education(models.Model):
    institution = models.CharField(max_length=150)
    degree = models.CharField(max_length=150, help_text="e.g. BS Software Engineering")
    start_year = models.PositiveSmallIntegerField()
    end_year = models.PositiveSmallIntegerField(null=True, blank=True, help_text="Leave empty if ongoing.")
    description = models.TextField(blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "-start_year"]
        verbose_name_plural = "Education"

    def __str__(self):
        return f"{self.degree} - {self.institution}"

    @property
    def period(self):
        return f"{self.start_year} - {self.end_year or 'Present'}"


class Experience(models.Model):
    role = models.CharField(max_length=150)
    company = models.CharField(max_length=150)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True, help_text="Leave empty if current.")
    description = models.TextField(blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "-start_date"]

    def __str__(self):
        return f"{self.role} at {self.company}"

    @property
    def period(self):
        start = self.start_date.strftime("%b %Y")
        end = self.end_date.strftime("%b %Y") if self.end_date else "Present"
        return f"{start} - {end}"
