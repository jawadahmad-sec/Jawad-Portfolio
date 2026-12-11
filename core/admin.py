from django.contrib import admin
from .models import Certification, Project, Profile, ResearchInterest


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    """Admin configuration for Profile model."""
    list_display = ('name', 'title', 'email')
    search_fields = ('name', 'email', 'title')
    fieldsets = (
        ('Basic Info', {'fields': ('name', 'title', 'bio', 'email', 'whatsapp')}),
        ('Profile Image & CV', {'fields': ('profile_image', 'cv_file')}),
        ('Social Links', {'fields': ('github_url', 'linkedin_url', 'credly_url')}),
    )


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    """Admin configuration for Certification model."""
    list_display = ('title', 'issuer', 'date_earned', 'verification_url')
    list_filter = ('date_earned',)
    search_fields = ('title', 'issuer')
    fieldsets = (
        ('Certification Details', {'fields': ('title', 'issuer', 'date_earned')}),
        ('Media', {'fields': ('image', 'verification_url')}),
    )


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    """Admin configuration for Project model."""
    list_display = ('title', 'date', 'is_fyp', 'status')
    list_filter = ('date', 'is_fyp')
    search_fields = ('title', 'tech_stack')
    list_editable = ('is_fyp',)
    fieldsets = (
        ('Project Info', {'fields': ('title', 'description', 'tech_stack', 'date', 'is_fyp', 'status')}),
        ('Links', {'fields': ('github_link', 'live_demo_url')}),
    )


@admin.register(ResearchInterest)
class ResearchInterestAdmin(admin.ModelAdmin):
    """Admin configuration for ResearchInterest model."""
    list_display = ('title', 'order')
    list_filter = ()
    search_fields = ('title',)
    ordering = ('order',)
    list_editable = ('order',)