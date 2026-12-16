from django.shortcuts import render

from equipment.models import Equipment


def home(request):
    fleet = Equipment.objects.filter(is_active=True).order_by("sort_order", "pk")
    featured = {}
    for machine in fleet:
        featured.setdefault(machine.category, machine)
        if len(featured) == 3:
            break
    return render(request, "core/home.html", {"featured": featured.values()})


def services(request):
    return render(request, "core/services.html")


def about(request):
    return render(request, "core/about.html")


def contacts(request):
    return render(request, "core/contacts.html")
