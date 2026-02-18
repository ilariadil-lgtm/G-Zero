import os
import django
from datetime import date, timedelta
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# Moved imports after setup is done to avoid app registry errors
# However, for script usage, typically we keep them here.
# To satisfy flake8 E402, we can ignore it or move them.
# Moving them might break if they rely on setup() being called first
# (which they do for models).
# So I will use # noqa: E402
from django.contrib.auth.models import User  # noqa: E402
from projects.models import (  # noqa: E402
    Project, ProjectPhase, Material, TimeLog
)


def populate():
    # Create Superuser
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'admin')
        print("Superuser created: admin/admin")

    # Project 1: Website Redesign (Overdue/Urgent)
    p1, created = Project.objects.get_or_create(
        title="Website Redesign",
        defaults={
            'client': "TechCorp",
            'description': "Complete overhaul of the corporate website.",
            'start_date': date.today() - timedelta(days=30),
            'deadline': date.today() - timedelta(days=2),  # Overdue
            'status': 'active'
        }
    )

    if created:
        # Phases
        ProjectPhase.objects.create(
            project=p1, name="Wireframing", is_completed=True, order=1
        )
        ProjectPhase.objects.create(
            project=p1, name="Design Mockups", is_completed=True, order=2
        )
        ProjectPhase.objects.create(
            project=p1, name="Frontend Dev", is_completed=False, order=3
        )
        ProjectPhase.objects.create(
            project=p1, name="Backend Integration", is_completed=False, order=4
        )

        # Materials
        Material.objects.create(
            project=p1, name="Design Specs.pdf",
            icon_class="fas fa-file-pdf", url="https://example.com/specs.pdf"
        )
        Material.objects.create(
            project=p1, name="Assets Folder",
            icon_class="fas fa-folder", url="https://example.com/assets"
        )

        # Logs
        # Add logs for the current week to show on chart
        today = date.today()
        # Monday of this week
        start_of_week = today - timedelta(days=today.weekday())

        for i in range(5):
            day = start_of_week + timedelta(days=i)
            if day <= today:
                TimeLog.objects.create(
                    project=p1,
                    date=day,
                    hours=random.uniform(2, 6),
                    description="Development"
                )
        print(f"Project '{p1.title}' created.")

    # Project 2: Mobile App MVP (Active)
    p2, created = Project.objects.get_or_create(
        title="Mobile App MVP",
        defaults={
            'client': "StartupX",
            'description': "MVP for the new delivery app.",
            'start_date': date.today() - timedelta(days=10),
            'deadline': date.today() + timedelta(days=15),
            'status': 'active'
        }
    )
    if created:
        print(f"Project '{p2.title}' created.")


if __name__ == '__main__':
    populate()
