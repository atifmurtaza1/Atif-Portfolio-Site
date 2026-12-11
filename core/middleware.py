from django.http import HttpResponse
from django.urls import reverse

from .ratelimit import client_ip, is_limited


class AdminLoginRateLimitMiddleware:
    """Limit login attempts on the REAL admin (/management-portal/login/)."""

    LIMIT = 10
    WINDOW = 15 * 60

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.method == "POST" and request.path == reverse("admin:login"):
            if is_limited(f"admin-login:{client_ip(request)}", self.LIMIT, self.WINDOW):
                return HttpResponse(
                    "Too many login attempts. Please try again in 15 minutes.",
                    status=429,
                    content_type="text/plain",
                )
        return self.get_response(request)
