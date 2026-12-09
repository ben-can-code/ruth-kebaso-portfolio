from django.contrib import admin
from django.utils.html import format_html

from .models import (
    Certification,
    ContactMessage,
    Education,
    Profile,
    Project,
    Skill,
    WorkExperience,
)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Your name & headline", {
            "description": "This appears on the hero section of the homepage.",
            "fields": ("name", "title", "tagline"),
        }),
        ("Introduction (Hero section)", {
            "description": "The short paragraph shown on the front page under your title.",
            "fields": ("introduction",),
        }),
        ("About me section", {
            "description": "The longer paragraph shown in the About section.",
            "fields": ("about",),
        }),
        ("Contact details", {
            "fields": ("email", "phone", "location"),
        }),
        ("Social links", {
            "fields": ("linkedin_url", "github_url"),
        }),
        ("Profile image & CV", {
            "description": "Upload your photo and CV/resume file here.",
            "fields": ("profile_image", "resume"),
        }),
        ("SEO (search engine)", {
            "description": "Optional. Controls how your site appears in Google search results.",
            "classes": ("collapse",),
            "fields": ("seo_title", "seo_description"),
        }),
    )

    def has_add_permission(self, request):
        return not Profile.objects.exists() and super().has_add_permission(request)

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(WorkExperience)
class WorkExperienceAdmin(admin.ModelAdmin):
    list_display = ("role", "organization", "start_date", "end_date", "current_role", "display_order")
    list_filter = ("current_role",)
    list_editable = ("display_order",)
    search_fields = ("role", "organization", "responsibilities")
    ordering = ("display_order",)
    fieldsets = (
        ("Job details", {
            "fields": ("role", "organization", "location", "current_role"),
        }),
        ("Dates", {
            "description": "Use any format, e.g. 'Jan 2022' or '2022'.",
            "fields": ("start_date", "end_date"),
        }),
        ("Responsibilities & achievements", {
            "description": "Add one responsibility or achievement per line.",
            "fields": ("responsibilities",),
        }),
        ("Display order", {
            "description": "Lower number = shown first. Set to 0 for most recent job.",
            "fields": ("display_order",),
        }),
    )


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "technologies", "featured", "display_order")
    list_filter = ("featured",)
    list_editable = ("featured", "display_order")
    search_fields = ("title", "description", "technologies")
    ordering = ("display_order", "title")
    fieldsets = (
        ("Project info", {
            "fields": ("title", "description", "technologies"),
        }),
        ("Links", {
            "fields": ("github_url", "demo_url"),
        }),
        ("Image", {
            "description": "Optional screenshot or preview image.",
            "fields": ("image",),
        }),
        ("Display", {
            "fields": ("featured", "display_order"),
        }),
    )


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "display_order")
    list_filter = ("category",)
    list_editable = ("category", "display_order")
    search_fields = ("name",)
    ordering = ("category", "display_order", "name")
    fieldsets = (
        (None, {
            "description": (
                "Technical skills: IT support, Excel, Power BI, Tableau, networking, cloud, cybersecurity, etc.\n"
                "Professional skills: communication, problem solving, teamwork, etc."
            ),
            "fields": ("name", "category", "display_order"),
        }),
    )


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("qualification", "institution", "field_of_study", "start_date", "end_date", "display_order")
    list_editable = ("display_order",)
    search_fields = ("qualification", "institution", "field_of_study")
    ordering = ("display_order",)
    fieldsets = (
        ("Qualification", {
            "fields": ("qualification", "field_of_study", "institution"),
        }),
        ("Dates", {
            "description": "Use any format, e.g. '2019' or 'Sep 2019'.",
            "fields": ("start_date", "end_date"),
        }),
        ("Additional details", {
            "fields": ("details",),
        }),
        ("Display order", {
            "fields": ("display_order",),
        }),
    )


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ("name", "issuer", "date_awarded", "display_order")
    list_editable = ("display_order",)
    search_fields = ("name", "issuer")
    ordering = ("display_order",)
    fieldsets = (
        ("Certification details", {
            "fields": ("name", "issuer", "date_awarded", "credential_url"),
        }),
        ("Display order", {
            "fields": ("display_order",),
        }),
    )


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("subject", "name", "email", "created_at", "is_read")
    list_filter = ("is_read", "created_at")
    list_editable = ("is_read",)
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("name", "email", "subject", "message", "created_at")
    ordering = ("-created_at",)

    def has_add_permission(self, request):
        return False
