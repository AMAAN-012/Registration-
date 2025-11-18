from django.urls import path
from django.views.generic.base import RedirectView

from .views import (
    # API Views
    EventListView,
    EventDetailView,
    RegisterForEventView,
    UserRegistrationsView,
    CancelRegistrationView,

    # Template Views
    EventListTemplateView,
    EventDetailTemplateView,
    event_registration_form_view,
    UserRegistrationsTemplateView,
    cancel_registration_view,
)

urlpatterns = [

    path('', RedirectView.as_view(url='/web/events/', permanent=True), name='home'),


    path('api/events/', EventListView.as_view(), name='event-list'),
    path('api/events/<int:pk>/', EventDetailView.as_view(), name='event-detail'),
    path('api/register/', RegisterForEventView.as_view(), name='event-register'),
    path('api/my-registrations/', UserRegistrationsView.as_view(), name='user-registrations'),
    path('api/my-registrations/<int:pk>/cancel/', CancelRegistrationView.as_view(), name='cancel-registration'), 
  
    path('web/events/', EventListTemplateView.as_view(), name='event-list-template'), 
    path('web/events/<int:pk>/', EventDetailTemplateView.as_view(), name='event-detail-template'),
    path('web/events/<int:pk>/register/', event_registration_form_view, name='event-registration-form'),
    path('my-registrations/', UserRegistrationsTemplateView.as_view(), name='my-registrations-template'),
    path('my-registrations/<int:pk>/cancel/', cancel_registration_view, name='cancel-registration-template'),
]
