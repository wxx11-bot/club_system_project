from django.contrib import admin
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['username', 'name', 'role', 'student_id', 'created_time']
    list_filter = ['role', 'created_time']
    search_fields = ['username', 'name', 'student_id']