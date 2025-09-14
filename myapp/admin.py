from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Proposal, Notification, Assignment

# --- Custom User Admin ---
class UserAdmin(BaseUserAdmin):
    # Fields to display in admin list view
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'is_staff', 'is_active')
    list_filter = ('role', 'is_staff', 'is_active')
    
    # Fields to search in admin
    search_fields = ('username', 'email', 'first_name', 'last_name')
    
    # Fieldsets for user edit page
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email', 'role')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    
    # Fields for creating a new user in admin
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'role', 'password1', 'password2', 'is_staff', 'is_active')}
        ),
    )

# Register the custom User admin
admin.site.register(User, UserAdmin)

# --- Other Models ---
@admin.register(Proposal)
class ProposalAdmin(admin.ModelAdmin):
    list_display = ('title', 'type', 'status', 'researcher', 'submitted_at')
    list_filter = ('status', 'type', 'submitted_at')
    search_fields = ('title', 'description', 'researcher__username')

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'type', 'read', 'time')
    list_filter = ('type', 'read', 'time')
    search_fields = ('title', 'comment', 'user__username')

@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    list_display = ('project', 'researcher', 'date')
    list_filter = ('date',)
    search_fields = ('project', 'researcher__username')
