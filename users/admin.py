from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

# Register Custom User model using Django UserAdmin
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ('id', 'username', 'email', 'first_name', 'last_name', 'is_staff')
    search_fields = ('username', 'email')
    ordering = ('username',)
