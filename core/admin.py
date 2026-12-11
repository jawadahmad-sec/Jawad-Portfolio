from django.contrib import admin
from .models import Certification, Project, Profile, ResearchInterest


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    """Admin configuration for Profile model."""
    list_display = ('name', 'title', 'email')
    search_fields = ('name', 'email', 'title')


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    """Admin configuration for Certification model."""
    list_display = ('title', 'issuer', 'date_earned')
    list_filter = ('date_earned',)
    search_fields = ('title', 'issuer')


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    """Admin configuration for Project model."""
    list_display = ('title', 'date', 'is_fyp')
    list_filter = ('date', 'is_fyp')
    search_fields = ('title', 'tech_stack')


@admin.register(ResearchInterest)
class ResearchInterestAdmin(admin.ModelAdmin):
    """Admin configuration for ResearchInterest model."""
    list_display = ('title', 'order')
    list_filter = ()
    search_fields = ('title',)
    ordering = ('order',)