"""Tiny cache-based rate limiter, plus a helper to read the client IP."""
from django.core.cache import cache


def client_ip(request):
    # REMOTE_ADDR is used on purpose: X-Forwarded-For can be spoofed by clients.
    # If you deploy behind a trusted reverse proxy, configure it to set REMOTE_ADDR
    # correctly (or adapt this function).
    return request.META.get("REMOTE_ADDR", "unknown")


def is_limited(key, limit, window_seconds):
    """Count one hit for `key`. Return True once more than `limit` hits
    happened within `window_seconds`."""
    cache_key = f"ratelimit:{key}"
    if cache.add(cache_key, 1, window_seconds):
        return False
    try:
        count = cache.incr(cache_key)
    except ValueError:  # key expired between add() and incr()
        cache.set(cache_key, 1, window_seconds)
        return False
    return count > limit
