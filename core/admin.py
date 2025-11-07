from django.contrib import admin
from .models import Owner, Pet, Appointment


@admin.register(Owner)
class OwnerAdmin(admin.ModelAdmin):
    list_display = ["name", "email", "phone", "created_at"]
    search_fields = ["name", "email", "phone"]
    list_filter = ["created_at", "updated_at"]
    readonly_fields = ["created_at", "updated_at"]


@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ["name", "pet_type", "breed", "chip_number", "birth_date", "owner", "created_at"]
    search_fields = ["name", "breed", "owner__name", "chip_number"]
    list_filter = ["pet_type", "created_at", "birth_date"]
    readonly_fields = ["created_at", "updated_at"]


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ["pet", "date", "time", "created_at"]
    search_fields = ["pet__name", "reason"]
    list_filter = ["date", "created_at"]
    readonly_fields = ["created_at", "updated_at"]
    date_hierarchy = "date"
