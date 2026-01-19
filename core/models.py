from django.db import models
from django.contrib.auth.models import User

class EventType(models.TextChoices):
    ACADEMIC = 'academic', 'Academic'
    EXTRACURRICULAR = 'extracurricular', 'Extracurricular'

class URGENCY_LEVELS(models.TextChoices):
    low = 'Low', 'low'
    mid = 'Mid', 'mid'
    high = 'High', 'high'


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20, blank=True)
    address = models.CharField(max_length=255, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True)
    department = models.ForeignKey('Department', on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.user.username


class Department(models.Model):
    name = models.CharField(max_length = 255)
    code = models.IntegerField()
    description = models.TextField()
    logo = models.ImageField(upload_to='department_logos/', blank=True, null=True)

    def __str__(self):
        return self.name

class Announcement(models.Model):

    title = models.CharField(max_length = 50)
    content = models.TextField()
    urgency = models.CharField(max_length=20, choices=URGENCY_LEVELS.choices, blank=True, null=True)
    date = models.DateTimeField(auto_now_add=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='announcements/', blank=True, null=True)

    def __str__(self):
        return self.title

class Event(models.Model):
    title = models.CharField(max_length=255)
    date = models.DateField()
    time = models.TimeField(null=True, blank=True)
    venue = models.CharField(max_length=255)
    eventtype = models.CharField(max_length=20, choices=EventType.choices)
    department = models.ForeignKey('Department', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='events/', blank=True, null=True)

    def __str__(self):
        return self.title


class ServiceForm(models.Model):
    title = models.CharField(max_length=255)
    file = models.FileField(upload_to='forms/')
    description = models.TextField(blank=True)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Feedback(models.Model):
    sender_name = models.CharField(max_length=255)
    email = models.EmailField()
    message = models.TextField()
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.sender_name
