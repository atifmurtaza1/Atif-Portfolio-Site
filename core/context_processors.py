from resume.models import Resume

from .models import Profile, SocialLink


def site_data(request):
    """Data needed on every page (navbar, footer, buttons)."""
    return {
        "profile": Profile.objects.first(),
        "social_links": SocialLink.objects.all(),
        "active_resume": Resume.objects.filter(is_active=True).order_by("-uploaded_at").first(),
    }
