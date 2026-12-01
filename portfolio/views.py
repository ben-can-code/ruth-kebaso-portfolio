from django.contrib import messages
from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import ContactForm
from .models import (
    Certification,
    Education,
    Profile,
    Project,
    Skill,
    WorkExperience,
)

def home(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you for reaching out. Your message has been sent.")
            return redirect(f"{reverse('home')}#contact")
    else:
        form = ContactForm()

    profile = Profile.objects.first()
    context = {
        "profile": profile,
        "projects": Project.objects.all(),
        "skills": Skill.objects.all(),
        "education": Education.objects.all(),
        "certifications": Certification.objects.all(),
        "experience": WorkExperience.objects.all(),
        "contact_form": form,
    }
    return render(request, "portfolio/home.html", context)