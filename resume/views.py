from django.http import FileResponse, Http404
from django.shortcuts import render

from core.models import Education, Experience, Skill
from projects.models import Project

from .models import Resume


def _current_resume():
    return Resume.objects.filter(is_active=True).order_by("-uploaded_at").first()


def resume_page(request):
    context = {
        "educations": Education.objects.all(),
        "experiences": Experience.objects.all(),
        "skills": Skill.objects.all(),
        "projects": Project.objects.all(),
    }
    return render(request, "resume/resume.html", context)


def resume_download(request):
    resume = _current_resume()
    if resume is None or not resume.file:
        raise Http404("No resume has been uploaded yet.")
    try:
        handle = resume.file.open("rb")
    except FileNotFoundError:
        raise Http404("Resume file is missing.")
    return FileResponse(handle, as_attachment=True, filename="Atif_Murtaza_Resume.pdf", content_type="application/pdf")
