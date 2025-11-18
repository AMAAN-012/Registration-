
from rest_framework import serializers
from .models import Event, Registration
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']

class EventSerializer(serializers.ModelSerializer):
    organizer = UserSerializer(read_only=True)
    class Meta:
        model = Event
        fields = ['id', 'title', 'description', 'date', 'location', 'organizer']

class RegistrationSerializer(serializers.ModelSerializer):

    user = UserSerializer(read_only=True)
    event = EventSerializer(read_only=True)
    

    event_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Registration
        fields = ['id', 'user', 'event', 'event_id', 'registered_at']