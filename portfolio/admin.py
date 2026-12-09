from django.contrib import admin
from django.contrib.admin import AdminSite

from .models import (
    Certification,
    ContactMessage,
    Education,
    Profile,
    Project,
    Skill,
    WorkExperience,
)

# ── Custom admin site title ────────────────────────────────────────
admin.site.site_header = "Ruth Kebaso — Portfolio Admin"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Edit your portfolio content"


# ── 1. About me (Profile) ─────────────────────────────────────────
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ("🏠  Home — name & headline", {
            "description": "Shown in the hero section at the top of the page.",
            "fields": ("name", "title", "tagline", "introduction"),
        }),
        ("👤  About me section", {
            "description": "The paragraph shown in the About me section.",
            "fields": ("about",),
        }),
        ("📞  Contact details", {
            "fields": ("email", "phone", "location"),
        }),
        ("🔗  Social links", {
            "fields": ("linkedin_url", "github_url"),
        }),
        ("🖼️  Profile photo & CV file", {
            "description": "Upload your photo and CV/resume here.",
            "fields": ("profile_image", "resume"),
        }),
        ("🔍  SEO (optional)", {
            "description": "Controls how your site looks in Google search results.",
            "classes": ("collapse",),
            "fields": ("seo_title", "seo_description"),
        }),
    )

    def has_add_permission(self, request):
        return not Profile.objects.exists() and super().has_add_permission(request)

    def has_delete_permission(self, request, obj=None):
        return False


# ── 2. Skills ─────────────────────────────────────────────────────
@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "display_order")
    list_filter = ("category",)
    list_editable = ("category", "display_order")
    search_fields = ("name",)
    ordering = ("category", "display_order", "name")
    fieldsets = (
        ("Skill", {
            "description": (
                "Category guide → Technical: IT support, Excel, Power BI, Tableau, networking, cloud, cybersecurity. "
                "Professional: communication, problem solving, teamwork, etc."
            ),
            "fields": ("name", "category", "display_order"),
        }),
    )


# ── 3. Education ──────────────────────────────────────────────────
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
            "description": "Any format works — e.g. '2019' or 'Sep 2019'.",
            "fields": ("start_date", "end_date"),
        }),
        ("Additional details", {
            "fields": ("details",),
        }),
        ("Display order", {
            "description": "Lower number = shown first on the page.",
            "fields": ("display_order",),
        }),
    )


# ── 4. Certifications & training ──────────────────────────────────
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
            "description": "Lower number = shown first on the page.",
            "fields": ("display_order",),
        }),
    )


# ── 5. Employment history ─────────────────────────────────────────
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
            "description": "Any format works — e.g. 'Jan 2022' or '2022'. Leave end date blank if current role.",
            "fields": ("start_date", "end_date"),
        }),
        ("Responsibilities & achievements", {
            "description": "Add one responsibility or achievement per line.",
            "fields": ("responsibilities",),
        }),
        ("Display order", {
            "description": "Lower number = shown first. Use 0 for your most recent job.",
            "fields": ("display_order",),
        }),
    )


# ── 6. Projects ───────────────────────────────────────────────────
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
            "description": "Optional screenshot or preview image for the project card.",
            "fields": ("image",),
        }),
        ("Display", {
            "fields": ("featured", "display_order"),
        }),
    )


# ── 7. Contact messages (read-only inbox) ─────────────────────────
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
