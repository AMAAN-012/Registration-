# events/models.py
from django.db import models
from django.contrib.auth.models import User

class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateTimeField()
    location = models.CharField(max_length=200)
    organizer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='organized_events')

    def __str__(self):
        return self.title

class Registration(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    registered_at = models.DateTimeField(auto_now_add=True)

    # --- NAYI AUR UPDATED FIELDS ---
    EDUCATION_CHOICES = [
        ('School', 'School Level'),
        ('UG', 'Undergraduate (UG)'),
        ('PG', 'Postgraduate (PG)'),
        ('Other', 'Other'),
    ]
    education_level = models.CharField(max_length=10, choices=EDUCATION_CHOICES, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    phone_number = models.CharField(max_length=15, null=True, blank=True)

    class Meta:
        unique_together = ('user', 'event')

    def __str__(self):
        return f'{self.user.username} registered for {self.event.title}'