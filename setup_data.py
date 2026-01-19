import os
import django
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'uni_portal.settings')
django.setup()

from django.contrib.auth.models import User
from core.models import Department, Announcement, Event, Profile, EventType, URGENCY_LEVELS

def setup():
    # Create Superuser
    if not User.objects.filter(username='admin').exists():
        user = User.objects.create_superuser('admin', 'admin@uni.edu', 'admin')
        print(f"Superuser 'admin' created.")
        # Create Profile for admin
        Profile.objects.create(user=user, phone="123-456-7890", address="Admin Office")
    else:
        print("Superuser 'admin' already exists.")

    # Create Departments
    dept_cs, _ = Department.objects.get_or_create(
        name="Computer Science", 
        defaults={'code': 101, 'description': "Department of Computer Science and Engineering"}
    )
    dept_eng, _ = Department.objects.get_or_create(
        name="English Literature", 
        defaults={'code': 202, 'description': "Department of English Literature"}
    )
    
    # Create Announcements
    Announcement.objects.get_or_create(
        title="Semester Registration Open",
        defaults={
            'content': "Registration for the upcoming semester is now open. Please visit the student portal.",
            'urgency': URGENCY_LEVELS.high,
            'department': dept_cs
        }
    )
    Announcement.objects.get_or_create(
        title="Library Maintenance",
        defaults={
            'content': "The main library will be closed for maintenance this Sunday.",
            'urgency': URGENCY_LEVELS.mid,
            'department': dept_eng
        }
    )

    # Create Events
    Event.objects.get_or_create(
        title="Hackathon 2026",
        defaults={
            'date': datetime.now().date() + timedelta(days=5),
            'venue': "Main Auditorium",
            'eventtype': EventType.EXTRACURRICULAR,
            'department': dept_cs
        }
    )
    Event.objects.get_or_create(
        title="Shakespeare Symposium",
        defaults={
            'date': datetime.now().date() + timedelta(days=10),
            'venue': "Hall B",
            'eventtype': EventType.ACADEMIC,
            'department': dept_eng
        }
    )

    print("Initial data populated successfully.")

if __name__ == '__main__':
    setup()
