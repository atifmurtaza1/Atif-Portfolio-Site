import logging

from django.shortcuts import render
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_http_methods

from projects.models import Project

from .models import Education, Experience, Skill
from .ratelimit import client_ip, is_limited

security_log = logging.getLogger("core.security")


def home(request):
    context = {
        "featured_projects": Project.objects.filter(featured=True)[:3],
        "skills": Skill.objects.all(),
    }
    return render(request, "core/home.html", context)


def about(request):
    context = {
        "educations": Education.objects.all(),
        "experiences": Experience.objects.all(),
    }
    return render(request, "core/about.html", context)


@never_cache
@require_http_methods(["GET", "POST"])
def fake_admin_login(request):
    """DECOY login page.

    It never authenticates anyone, never reads or stores the submitted
    credentials, and has no connection to the real admin (/management-portal/).
    """
    error = None
    if request.method == "POST":
        # Note: request.POST is deliberately never read here.
        ip = client_ip(request)
        if is_limited(f"decoy-login:{ip}", limit=5, window_seconds=5 * 60):
            error = "Too many attempts. Try again later."
        else:
            error = "Invalid credentials. Access denied."
        security_log.info("Decoy login attempt from %s", ip)  # IP only, no credentials
    response = render(request, "core/fake_admin_login.html", {"error": error})
    response["X-Robots-Tag"] = "noindex, nofollow"
    return response
