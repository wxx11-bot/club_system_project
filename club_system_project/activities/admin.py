from django.contrib import admin
from .models import Activity, ActivitySign

@admin.register(Activity)
class ActivityAdmin(admin.ModelAdmin):
    list_display = ['name', 'club', 'activity_time', 'location', 'deadline']
    list_filter = ['activity_time', 'deadline']
    search_fields = ['name', 'club__name']

@admin.register(ActivitySign)
class ActivitySignAdmin(admin.ModelAdmin):
    list_display = ['user', 'activity', 'sign_time', 'attended']
    list_filter = ['sign_time', 'attended']
    search_fields = ['user__username', 'activity__name']