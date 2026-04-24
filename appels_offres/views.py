from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import AppelOffre

@login_required
def liste(request):
    aos = AppelOffre.objects.all()
    return render(request, 'appels_offres/liste.html', {'aos': aos})

@login_required
def ajouter(request):
    return render(request, 'appels_offres/ajouter.html')

@login_required
def detail(request, pk):
    ao = get_object_or_404(AppelOffre, pk=pk)
    return render(request, 'appels_offres/detail.html', {'ao': ao})

@login_required
def modifier(request, pk):
    ao = get_object_or_404(AppelOffre, pk=pk)
    return render(request, 'appels_offres/modifier.html', {'ao': ao})