from django.db import models


def profile_image_path(instance, filename):
    return f'profile/{filename}'


def cv_path(instance, filename):
    return f'cv/{filename}'


def cert_image_path(instance, filename):
    return f'certifications/{filename}'


class Profile(models.Model):
    """Single model to hold portfolio owner info."""
    name = models.CharField(max_length=100, help_text="Your full name")
    title = models.CharField(max_length=200, help_text="Professional title/role", blank=True)
    bio = models.TextField(help_text="Short professional bio")
    email = models.EmailField(max_length=100, help_text="Contact email")
    whatsapp = models.CharField(max_length=50, blank=True, help_text="WhatsApp number (e.g. +923001234567)")
    profile_image = models.ImageField(
        upload_to=profile_image_path,
        blank=True,
        null=True,
        help_text="Profile photo for hero section"
    )
    cv_file = models.FileField(
        upload_to=cv_path,
        blank=True,
        null=True,
        help_text="CV/Resume for download"
    )
    github_url = models.URLField(blank=True, help_text="GitHub profile URL")
    linkedin_url = models.URLField(blank=True, help_text="LinkedIn profile URL")
    credly_url = models.URLField(blank=True, help_text="Credly profile URL")

    def __str__(self):
        return self.name


class Certification(models.Model):
    """Certifications earned."""
    title = models.CharField(max_length=200, help_text="Certification name")
    issuer = models.CharField(max_length=200, help_text="Issuing organization")
    date_earned = models.DateField(help_text="Date earned (YYYY-MM-DD)")
    image = models.ImageField(
        upload_to=cert_image_path,
        blank=True,
        null=True,
        help_text="Certification badge/image"
    )
    verification_url = models.URLField(
        blank=True, help_text="Optional verification URL (e.g., Credly link)"
    )

    def __str__(self):
        return self.title


class Project(models.Model):
    """Portfolio projects."""
    title = models.CharField(max_length=200, help_text="Project title")
    description = models.TextField(help_text="Project description")
    tech_stack = models.CharField(
        max_length=500, help_text="Technologies used (comma-separated)"
    )
    github_link = models.URLField(help_text="GitHub repository link", blank=True)
    live_demo_url = models.URLField(blank=True, help_text="Live demo URL")
    date = models.DateField(help_text="Project completion date (YYYY-MM-DD)")
    is_fyp = models.BooleanField(default=False, help_text="Mark as Final Year Project")
    status = models.CharField(max_length=100, blank=True, help_text="Current status (e.g., 'Live SOC detecting incidents')")

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-date']


class ResearchInterest(models.Model):
    """Research interests for the portfolio."""
    title = models.CharField(max_length=200, help_text="Research interest title")
    order = models.PositiveIntegerField(default=0, help_text="Display order")

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['order']
        verbose_name_plural = "Research Interests"