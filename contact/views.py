from django.contrib import messages
from django.shortcuts import redirect, render

from core.models import SocialLink
from core.ratelimit import client_ip, is_limited

from .forms import ContactForm


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        ip = client_ip(request)
        if is_limited(f"contact:{ip}", limit=5, window_seconds=3600):
            messages.error(request, "Too many messages from your network. Please try again later.")
        elif form.is_valid():
            if not form.cleaned_data["website"]:  # honeypot empty -> real visitor
                message = form.save(commit=False)
                message.ip_address = ip if ip != "unknown" else None
                message.save()
            # Bots filling the honeypot get the same success page, but nothing is saved.
            messages.success(request, "Thanks! Your message was sent. I'll reply as soon as I can.")
            return redirect("contact:contact")
    else:
        form = ContactForm()
    return render(
        request,
        "contact/contact.html",
        {"form": form, "contact_links": SocialLink.objects.all()},
    )
