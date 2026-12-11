from django.db import models
from django.urls import reverse
from django.utils.text import slugify

from core.utils import project_image_path
from core.validators import image_extension_validator, validate_image_size


class Project(models.Model):
    title = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140, unique=True, blank=True, help_text="Auto-filled from the title.")
    short_description = models.CharField(max_length=250)
    description = models.TextField(help_text="Full description for the project detail page.")
    screenshot = models.ImageField(
        upload_to=project_image_path,
        blank=True,
        validators=[image_extension_validator, validate_image_size],
        help_text="JPG, PNG or WebP, max 3 MB.",
    )
    technologies = models.CharField(max_length=250, help_text="Comma separated, e.g. Python, Django, SQLite")
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False, help_text="Show on the home page.")
    order = models.PositiveSmallIntegerField(default=0, help_text="Lower numbers appear first.")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "-created_at"]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title) or "project"
            slug, n = base, 2
            while Project.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base}-{n}"
                n += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("projects:detail", kwargs={"slug": self.slug})

    @property
    def tech_list(self):
        return [t.strip() for t in self.technologies.split(",") if t.strip()]
