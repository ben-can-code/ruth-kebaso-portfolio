from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=120, default="Ruth Kebaso")
    title = models.CharField(max_length=160, blank=True)
    tagline = models.CharField(max_length=200, blank=True)
    introduction = models.TextField(blank=True)
    about = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    location = models.CharField(max_length=120, blank=True)
    linkedin_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    profile_image = models.ImageField(upload_to="profile/", blank=True)
    resume = models.FileField(upload_to="cv/", blank=True)
    seo_title = models.CharField(max_length=70, blank=True)
    seo_description = models.CharField(max_length=160, blank=True)

    class Meta:
        verbose_name = "portfolio profile"
        verbose_name_plural = "portfolio profile"

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=160)
    description = models.TextField()
    technologies = models.CharField(
        max_length=300, blank=True, help_text="Separate technologies with commas."
    )
    image = models.ImageField(upload_to="projects/", blank=True)
    github_url = models.URLField(blank=True)
    demo_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "title"]

    def __str__(self):
        return self.title


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ("technical", "Technical"),
        ("professional", "Professional"),
    ]

    name = models.CharField(max_length=100)
    category = models.CharField(
        max_length=20, choices=CATEGORY_CHOICES, default="technical"
    )
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["category", "display_order", "name"]

    def __str__(self):
        return self.name


class Education(models.Model):
    qualification = models.CharField(max_length=180)
    institution = models.CharField(max_length=180)
    field_of_study = models.CharField(max_length=160, blank=True)
    start_date = models.CharField(max_length=40, blank=True)
    end_date = models.CharField(max_length=40, blank=True)
    details = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "-id"]
        verbose_name_plural = "education"

    def __str__(self):
        return f"{self.qualification} — {self.institution}"


class Certification(models.Model):
    name = models.CharField(max_length=180)
    issuer = models.CharField(max_length=160, blank=True)
    date_awarded = models.CharField(max_length=40, blank=True)
    credential_url = models.URLField(blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "-id"]

    def __str__(self):
        return self.name


class WorkExperience(models.Model):
    role = models.CharField(max_length=160)
    organization = models.CharField(max_length=160)
    location = models.CharField(max_length=120, blank=True)
    start_date = models.CharField(max_length=40, blank=True)
    end_date = models.CharField(max_length=40, blank=True)
    current_role = models.BooleanField(default=False)
    responsibilities = models.TextField(
        blank=True, help_text="Add one responsibility or achievement per line."
    )
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "-id"]

    def __str__(self):
        return f"{self.role} — {self.organization}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=160)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.subject} — {self.name}"
