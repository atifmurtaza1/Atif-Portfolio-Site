"""Create sample content so the site looks complete on first run.

Usage:  python manage.py seed_data
All values are placeholders. Replace them in /management-portal/.
"""
from datetime import date

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand

from core.models import Education, Experience, Profile, Skill, SocialLink
from projects.models import Project
from resume.models import Resume


def build_pdf(lines):
    """Build a tiny one-page PDF (no extra libraries needed)."""

    def esc(text):
        return text.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")

    content = "BT /F1 12 Tf 50 780 Td 18 TL " + " ".join(f"({esc(l)}) Tj T*" for l in lines) + " ET"
    objects = [
        "<< /Type /Catalog /Pages 2 0 R >>",
        "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Contents 4 0 R "
        "/Resources << /Font << /F1 5 0 R >> >> >>",
        f"<< /Length {len(content)} >>\nstream\n{content}\nendstream",
        "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
    ]
    out = b"%PDF-1.4\n"
    offsets = []
    for number, body in enumerate(objects, start=1):
        offsets.append(len(out))
        out += f"{number} 0 obj\n{body}\nendobj\n".encode("latin-1")
    xref_at = len(out)
    out += f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n".encode()
    for offset in offsets:
        out += f"{offset:010d} 00000 n \n".encode()
    out += f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref_at}\n%%EOF\n".encode()
    return out


class Command(BaseCommand):
    help = "Load placeholder portfolio content (only fills tables that are empty)."

    def handle(self, *args, **options):
        if not Profile.objects.exists():
            Profile.objects.create(
                full_name="Atif Murtaza",
                headline="Python/Django Backend Developer",
                intro=(
                    "I'm a Software Engineering student who builds reliable web backends with "
                    "Python and Django. I like clean data models, readable code and secure defaults."
                ),
                bio=(
                    "Placeholder biography. Replace this text in the admin dashboard with a short "
                    "story about your background, what you build and what you are looking for."
                ),
                technical_background=(
                    "Placeholder. Describe your experience with Python, Django, databases, "
                    "REST APIs and the tools you use every day."
                ),
                career_interests=(
                    "Placeholder. Backend engineering, API design, web security and "
                    "building maintainable software in a team."
                ),
                personal_intro="Placeholder. Add a few lines about yourself outside of work.",
                email="your.email@example.com",
                location="Karachi, Pakistan",
            )

        if not SocialLink.objects.exists():
            SocialLink.objects.create(platform="github", url="https://github.com/your-username", order=1)
            SocialLink.objects.create(platform="linkedin", url="https://www.linkedin.com/in/your-profile", order=2)

        if not Skill.objects.exists():
            skills = {
                "backend": ["Python", "Django", "Django REST Framework", "REST APIs"],
                "database": ["SQLite", "PostgreSQL", "Django ORM"],
                "frontend": ["HTML5", "CSS3", "JavaScript", "Bootstrap 5"],
                "tools": ["Git & GitHub", "Linux", "Postman"],
            }
            for category, names in skills.items():
                for order, name in enumerate(names):
                    Skill.objects.create(name=name, category=category, order=order)

        if not Education.objects.exists():
            Education.objects.create(
                institution="Your University Name",
                degree="BS Software Engineering",
                start_year=2023,
                description="Placeholder. Relevant coursework: data structures, databases, web engineering.",
            )

        if not Experience.objects.exists():
            Experience.objects.create(
                role="Backend Developer Intern (placeholder)",
                company="Company Name",
                start_date=date(2025, 6, 1),
                end_date=date(2025, 8, 31),
                description="Placeholder. Describe what you built and which technologies you used.",
            )

        if not Project.objects.exists():
            samples = [
                ("Task Manager API", "A REST API for managing tasks with user authentication.",
                 "Python, Django, Django REST Framework, SQLite", True),
                ("Blog Platform", "A multi-author blog with categories, comments and an admin dashboard.",
                 "Python, Django, Bootstrap 5, PostgreSQL", True),
                ("Library Management System", "Track books, members and loans with search and reports.",
                 "Python, Django, SQLite, HTML/CSS", True),
            ]
            for order, (title, short, tech, featured) in enumerate(samples):
                Project.objects.create(
                    title=title,
                    short_description=short,
                    description=(
                        f"{short}\n\nThis is placeholder text. Edit it in the admin dashboard to explain "
                        "the problem you solved, your approach and what you learned."
                    ),
                    technologies=tech,
                    github_url="https://github.com/your-username/project",
                    live_url="https://example.com",
                    featured=featured,
                    order=order,
                )

        if not Resume.objects.exists():
            pdf = build_pdf([
                "Atif Murtaza",
                "Python/Django Backend Developer",
                "",
                "Sample resume - replace this file in /management-portal/ > Resumes.",
            ])
            resume = Resume(title="Resume")
            resume.file.save("sample-resume.pdf", ContentFile(pdf), save=True)

        self.stdout.write(self.style.SUCCESS("Sample data loaded."))
