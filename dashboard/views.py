from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db import models
from django.utils import timezone

from accounts.decorators import role_requis
from appels_offres.models import AppelOffre


@login_required
def redirect_dashboard(request):
    try:
        role = request.user.profil.role
    except Exception:
        return redirect('accounts:login')

    if role == 'admin':
        return redirect('dashboard:admin')
    elif role == 'directeur':
        return redirect('dashboard:directeur')
    elif role == 'fonctionnaire':
        return redirect('dashboard:fonctionnaire')

    return redirect('accounts:login')


@login_required
@role_requis('admin')
def admin_dashboard(request):
    total_ao = AppelOffre.objects.count()
    ao_en_preparation = AppelOffre.objects.filter(statut__etat__icontains='préparation').count()
    ao_publies = AppelOffre.objects.filter(statut__etat__icontains='publié').count()
    ao_notifies = AppelOffre.objects.filter(statut__etat__icontains='notifié').count()

    derniers_ao = (
        AppelOffre.objects
        .select_related('statut', 'type_ao', 'nature', 'createur')
        .order_by('-id_ao')[:10]
    )

    repartition_statuts = (
        AppelOffre.objects
        .values(etat=models.F('statut__etat'))
        .annotate(count=models.Count('id_ao'))
    )

    repartition_types = (
        AppelOffre.objects
        .values(type=models.F('type_ao__type'))
        .annotate(count=models.Count('id_ao'))
    )

    return render(request, 'dashboard/admin_dashboard.html', {
        'total_ao': total_ao,
        'ao_en_preparation': ao_en_preparation,
        'ao_publies': ao_publies,
        'ao_notifies': ao_notifies,
        'derniers_ao': derniers_ao,
        'repartition_statuts': repartition_statuts,
        'repartition_types': repartition_types,
        'annee_courante': timezone.now().year,
    })


@login_required
@role_requis('directeur')
def directeur_dashboard(request):
    total_ao = AppelOffre.objects.count()
    ao_publies = AppelOffre.objects.filter(statut__etat__icontains='publié').count()
    ao_notifies = AppelOffre.objects.filter(statut__etat__icontains='notifié').count()

    derniers_ao = (
        AppelOffre.objects
        .select_related('statut', 'type_ao', 'nature', 'createur')
        .order_by('-id_ao')[:10]
    )

    return render(request, 'dashboard/directeur_dashboard.html', {
        'total_ao': total_ao,
        'ao_publies': ao_publies,
        'ao_notifies': ao_notifies,
        'derniers_ao': derniers_ao,
        'annee_courante': timezone.now().year,
    })


@login_required
@role_requis('fonctionnaire')
def fonctionnaire_dashboard(request):
    mes_ao = (
        AppelOffre.objects
        .filter(createur=request.user)
        .select_related('statut', 'type_ao', 'nature')
        .order_by('-id_ao')
    )

    return render(request, 'dashboard/fonctionnaire_dashboard.html', {
        'mes_ao': mes_ao,
        'total_mes_ao': mes_ao.count(),
        'annee_courante': timezone.now().year,
    })