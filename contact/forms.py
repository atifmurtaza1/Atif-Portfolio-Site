import time

from django import forms
from django.core import signing

from .models import ContactMessage

SALT = "contact-form-timer"
MIN_SECONDS = 3  # humans need more than this to fill in the form


class ContactForm(forms.ModelForm):
    # Honeypot: hidden from people with CSS; bots tend to fill it in.
    website = forms.CharField(required=False, label="Website")
    # Signed timestamp of when the form was displayed.
    started_at = forms.CharField(widget=forms.HiddenInput)

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "autocomplete": "name"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "autocomplete": "email"}),
            "subject": forms.TextInput(attrs={"class": "form-control"}),
            "message": forms.Textarea(attrs={"class": "form-control", "rows": 6}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["started_at"].initial = signing.dumps(int(time.time()), salt=SALT)
        self.fields["website"].widget.attrs.update({"tabindex": "-1", "autocomplete": "off"})

    def clean_name(self):
        name = self.cleaned_data["name"].strip()
        if len(name) < 2:
            raise forms.ValidationError("Please enter your name.")
        return name

    def clean_subject(self):
        subject = self.cleaned_data["subject"].strip()
        if len(subject) < 3:
            raise forms.ValidationError("Please enter a subject (at least 3 characters).")
        return subject

    def clean_message(self):
        message = self.cleaned_data["message"].strip()
        if len(message) < 10:
            raise forms.ValidationError("Your message is too short (at least 10 characters).")
        return message

    def clean_started_at(self):
        try:
            started = signing.loads(self.cleaned_data["started_at"], salt=SALT, max_age=24 * 3600)
        except signing.BadSignature:
            raise forms.ValidationError("This form expired. Reload the page and try again.")
        if time.time() - started < MIN_SECONDS:
            raise forms.ValidationError("That was very fast. Please check your message and send it again.")
        return started
