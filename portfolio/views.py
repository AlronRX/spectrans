from django.shortcuts import render


def completed_works(request):
    return render(request, "portfolio/completed_works.html")


def vis_works(request):
    return render(request, "portfolio/vis_works.html")
