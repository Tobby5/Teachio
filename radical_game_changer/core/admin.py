from django.contrib import admin

from .models import ContactSubmission, VolunteerRequest


@admin.register(ContactSubmission)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("full_name", "email")


@admin.register(VolunteerRequest)
class VolunteerAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "created_at")
    search_fields = ("full_name", "email")
