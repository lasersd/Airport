from django.contrib import admin
from .models import Airport, Flight, Passenger
# Register your models here.
class flightAdmin(admin.ModelAdmin):
    list_display = ("id", "origin", "destination", "duration")
    
class PassengerAdmin(admin.ModelAdmin):
    filter_horizontal = ("flights",)
    
admin.site.register(Airport)
admin.site.register(Flight, flightAdmin)
admin.site.register(Passenger, PassengerAdmin)