from django.contrib import admin
from .models import Application

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "course_name", "start_date", "payment_method", "status")
    list_filter = ("status", "payment_method", "start_date")
    search_fields = ("course_name", "user__username")
    list_per_page = 10
