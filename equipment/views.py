from django.shortcuts import render

from .models import Equipment


def catalog(request):
    fleet = list(Equipment.objects.filter(is_active=True).order_by("sort_order", "pk"))
    categories = list(dict.fromkeys(item.category for item in fleet))
    current = request.GET.get("type")
    if current in categories:
        fleet = [item for item in fleet if item.category == current]
    else:
        current = None
    return render(request, "equipment/catalog.html", {
        "fleet": fleet, "categories": categories, "current": current,
    })
