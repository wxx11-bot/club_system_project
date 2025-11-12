from django.contrib import admin
from .models import Club, Member

@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display = ['name', 'leader', 'status', 'created_time']
    list_filter = ['status', 'created_time']
    search_fields = ['name']

@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ['user', 'club', 'status', 'join_time']
    list_filter = ['status', 'join_time']
    search_fields = ['user__username', 'club__name']