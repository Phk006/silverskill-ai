from django.core.management.base import BaseCommand

from profiles.models import Profile
from services.models import Service
from users.models import User


DEMO_EXPERTS = [
    {
        "username": "meera_finance",
        "email": "meera@example.com",
        "profession": "Retired CFO",
        "experience_years": 34,
        "skills": "cash flow, fundraising, compliance",
        "bio": "I help startups review financial models, budgets, and investor assumptions.",
        "location": "Bangalore",
        "services": [
            ("Financial model review", "Review assumptions, cash flow, and investor questions.", 650, "Finance"),
            ("Startup budgeting session", "One-on-one planning call for lean operating budgets.", 120, "Finance"),
        ],
    },
    {
        "username": "anita_teacher",
        "email": "anita@example.com",
        "profession": "Retired mathematics professor",
        "experience_years": 29,
        "skills": "math tutoring, curriculum, exam prep",
        "bio": "I support students, parents, and learning centers with practical math education.",
        "location": "Bangalore",
        "services": [
            ("Math tutoring package", "Four focused tutoring sessions for school mathematics.", 180, "Teaching"),
            ("Curriculum audit", "Review learning modules and improve lesson flow.", 420, "Teaching"),
        ],
    },
    {
        "username": "daniel_engineer",
        "email": "daniel@example.com",
        "profession": "Former engineering lead",
        "experience_years": 41,
        "skills": "design review, manufacturing, reliability",
        "bio": "I help teams review mechanical designs and avoid expensive production mistakes.",
        "location": "Remote",
        "services": [
            ("Mechanical design review", "Senior review for CAD, tolerances, and production risks.", 800, "Engineering"),
            ("Manufacturing readiness call", "Practical review before vendor conversations.", 250, "Engineering"),
        ],
    },
    {
        "username": "farah_mentor",
        "email": "farah@example.com",
        "profession": "Leadership mentor",
        "experience_years": 32,
        "skills": "leadership, interviews, manager coaching",
        "bio": "I coach early managers and professionals navigating career transitions.",
        "location": "Bangalore",
        "services": [
            ("Leadership mentoring", "Three sessions for new managers building confidence.", 300, "Mentoring"),
            ("Interview coaching", "Practice and feedback for senior role interviews.", 90, "Mentoring"),
        ],
    },
    {
        "username": "robert_ops",
        "email": "robert@example.com",
        "profession": "Operations consultant",
        "experience_years": 37,
        "skills": "process design, procurement, dashboards",
        "bio": "I help small businesses reduce operational confusion and improve reporting.",
        "location": "Remote",
        "services": [
            ("Operations process map", "Map one workflow and identify bottlenecks.", 500, "Consulting"),
            ("Vendor evaluation review", "Compare vendors and create a decision checklist.", 350, "Business"),
        ],
    },
]


class Command(BaseCommand):
    help = "Create approved demo retirees and services for MVP testing."

    def handle(self, *args, **options):
        for expert in DEMO_EXPERTS:
            user, _ = User.objects.get_or_create(
                username=expert["username"],
                defaults={"email": expert["email"], "is_retiree": True},
            )
            user.email = expert["email"]
            user.is_retiree = True
            user.set_password("demo12345")
            user.save()

            profile, _ = Profile.objects.get_or_create(
                user=user,
                defaults={
                    "profession": expert["profession"],
                    "experience_years": expert["experience_years"],
                    "skills": expert["skills"],
                    "bio": expert["bio"],
                    "location": expert["location"],
                    "is_approved": True,
                },
            )
            profile.profession = expert["profession"]
            profile.experience_years = expert["experience_years"]
            profile.skills = expert["skills"]
            profile.bio = expert["bio"]
            profile.location = expert["location"]
            profile.is_approved = True
            profile.save()

            for title, description, price, category in expert["services"]:
                service, _ = Service.objects.get_or_create(
                    user=user,
                    title=title,
                    defaults={
                        "description": description,
                        "price": price,
                        "category": category,
                        "is_approved": True,
                    },
                )
                service.description = description
                service.price = price
                service.category = category
                service.is_approved = True
                service.save()

        self.stdout.write(self.style.SUCCESS("Seeded 5 retirees and 10 approved services."))
