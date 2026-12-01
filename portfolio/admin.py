from django.contrib import admin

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
        ("Introduction", {"fields": ("name", "title", "tagline", "introduction", "about")}),
        ("Contact and social links", {
            "fields": ("email", "phone", "location", "linkedin_url", "github_url")
        }),
        ("Files", {"fields": ("profile_image", "resume")}),
        ("Search appearance", {"fields": ("seo_title", "seo_description")}),
    )

    def has_add_permission(self, request):
        return not Profile.objects.exists() and super().has_add_permission(request)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "featured", "display_order")
    list_filter = ("featured",)
    search_fields = ("title", "description", "technologies")
    list_editable = ("featured", "display_order")


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "display_order")
    list_filter = ("category",)
    search_fields = ("name",)
    list_editable = ("display_order",)


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("qualification", "institution", "display_order")
    search_fields = ("qualification", "institution", "field_of_study")


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ("name", "issuer", "date_awarded", "display_order")
    search_fields = ("name", "issuer")


@admin.register(WorkExperience)
class WorkExperienceAdmin(admin.ModelAdmin):
    list_display = ("role", "organization", "current_role", "display_order")
    list_filter = ("current_role",)
    search_fields = ("role", "organization", "responsibilities")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("subject", "name", "email", "created_at", "is_read")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("name", "email", "subject", "message", "created_at")
    list_editable = ("is_read",)
