from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from appels_offres.models import AppelOffre, Status


def dashboard_redirect(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    try:
        role = request.user.profil.role  # ← correction ici
    except:
        return redirect('login')

    if role == 'administrateur':
        return redirect('dashboard_admin')
    elif role == 'directeur':
        return redirect('dashboard_directeur')
    else:
        return redirect('dashboard_fonctionnaire')


@login_required
def dashboard_fonctionnaire(request):
    mes_ao       = AppelOffre.objects.filter(createur=request.user)
    total        = mes_ao.count()
    en_preparation = mes_ao.filter(statut__etat='En préparation').count()
    publies      = mes_ao.filter(statut__etat='Publié').count()
    notifies     = mes_ao.filter(statut__etat='Notifié').count()

    context = {
        'mes_ao'        : mes_ao,
        'total'         : total,
        'en_preparation': en_preparation,
        'publies'       : publies,
        'notifies'      : notifies,
    }
    return render(request, 'dashboard/fonctionnaire_dashboard.html', context)


@login_required
def dashboard_directeur(request):
    tous_ao = AppelOffre.objects.all()
    total   = tous_ao.count()

    statuts      = Status.objects.all()
    stats_statut = []
    for statut in statuts:
        count = AppelOffre.objects.filter(statut=statut).count()
        stats_statut.append({'etat': statut.etat, 'count': count})

    context = {
        'tous_ao'    : tous_ao,
        'total'      : total,
        'stats_statut': stats_statut,
    }
    return render(request, 'dashboard/directeur_dashboard.html', context)


@login_required
def dashboard_admin(request):
    from django.contrib.auth.models import User
    tous_ao    = AppelOffre.objects.all()
    tous_users = User.objects.all()

    statuts      = Status.objects.all()
    stats_statut = []
    for statut in statuts:
        count = AppelOffre.objects.filter(statut=statut).count()
        stats_statut.append({'etat': statut.etat, 'count': count})

    context = {
        'tous_ao'    : tous_ao,
        'total_ao'   : tous_ao.count(),
        'total_users': tous_users.count(),
        'stats_statut': stats_statut,
    }
    return render(request, 'dashboard/admin_dashboard.html', context)