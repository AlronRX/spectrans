from django.shortcuts import render
from .models import Equipment

def catalog(request):
    # Берем данные из базы, а не из старого списка
    fleet = Equipment.objects.filter(is_active=True)
    return render(request, "equipment/catalog.html", {"fleet": fleet})