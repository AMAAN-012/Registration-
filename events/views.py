
from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils.decorators import method_decorator
from django.urls import reverse_lazy
from django.contrib.auth.forms import UserCreationForm
from rest_framework import permissions, generics
from .models import Event, Registration
from .serializers import EventSerializer, RegistrationSerializer


class EventListView(generics.ListAPIView):
    queryset = Event.objects.all().order_by('date')
    serializer_class = EventSerializer

class EventDetailView(generics.RetrieveAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer

class RegisterForEventView(generics.CreateAPIView):
    serializer_class = RegistrationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class UserRegistrationsView(generics.ListAPIView):

    serializer_class = RegistrationSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get_queryset(self):
        return Registration.objects.filter(user=self.request.user)

class CancelRegistrationView(generics.DestroyAPIView):
    serializer_class = RegistrationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Registration.objects.filter(user=self.request.user)
    
class EventListTemplateView(ListView):
    model = Event
    template_name = 'events/event_list.html'

class EventDetailTemplateView(DetailView):
    model = Event
    template_name = 'events/event_detail.html'

@login_required
def event_registration_form_view(request, pk):
    event = get_object_or_404(Event, pk=pk)
    
    if request.method == 'POST':
        registration, created = Registration.objects.get_or_create(user=request.user, event=event)
        
        if created:
            messages.success(request, f"You have successfully registered for {event.title}!")
        else:
            messages.info(request, f"You are already registered for {event.title}.")
        
        return redirect('my-registrations-template')
    
    return redirect('event-detail-template', pk=pk)

@method_decorator(login_required, name='dispatch')
class UserRegistrationsTemplateView(ListView):
    model = Registration
    template_name = 'events/my_registrations.html'
    context_object_name = 'registrations'

    def get_queryset(self):
        return Registration.objects.filter(user=self.request.user).order_by('event__date')

@login_required
def cancel_registration_view(request, pk):
    registration = get_object_or_404(Registration, pk=pk, user=request.user)
    
    if request.method == 'POST':
        event_title = registration.event.title
        registration.delete()
        messages.success(request, f"Your registration for '{event_title}' has been canceled.")
        return redirect('my-registrations-template')

    return redirect('my-registrations-template')
class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'