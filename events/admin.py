from django.contrib import admin
from .models import Event, Registration

class EventAdmin(admin.ModelAdmin):
  
    list_display = ('title', 'date', 'location', 'organizer')
  
    search_fields = ('title', 'location')
   
    list_filter = ('date', 'location')

class RegistrationAdmin(admin.ModelAdmin):
    list_display = ('user', 'event', 'registered_at')
    list_filter = ('event',)

admin.site.register(Event, EventAdmin)
admin.site.register(Registration, RegistrationAdmin)