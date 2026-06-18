from django.shortcuts import render
from .models import Registration

def register(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        Registration.objects.create(name=name, email=email)
        return render(request, "accounts/success.html", {"name": name, "email": email})
    return render(request, "accounts/register.html")