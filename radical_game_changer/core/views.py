from django.shortcuts import redirect, render

from .models import ContactSubmission


def home(request):
    return render(request, "home.html")


def about(request):
    return render(request, "about.html")


def programs(request):
    return render(request, "programs.html")


def contact(request):
    if request.method == "POST":
        ContactSubmission.objects.create(
            full_name=request.POST.get("full_name", ""),
            email=request.POST.get("email", ""),
            message=request.POST.get("message", ""),
        )
        return redirect("contact")
    return render(request, "contact.html")
