from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import AppelOffre, Status, TypeAppelOffre, NatureAppelOffre


@login_required
def liste_ao(request):
    ao_list = AppelOffre.objects.all()
    return render(request, 'appels_offres/liste.html', {'ao_list': ao_list})


@login_required
def creer_ao(request):
    statuts = Status.objects.all()
    types   = TypeAppelOffre.objects.all()
    natures = NatureAppelOffre.objects.all()

    if request.method == 'POST':
        numero_ao      = request.POST.get('numero_ao')
        objet          = request.POST.get('objet')
        montant_estime = request.POST.get('montant_estime') or None
        statut_id      = request.POST.get('statut')
        type_ao_id     = request.POST.get('type_ao')
        nature_id      = request.POST.get('nature')

        if AppelOffre.objects.filter(numero_ao=numero_ao).exists():
            messages.error(request, "Ce numéro d'AO existe déjà !")
        else:
            AppelOffre.objects.create(
                numero_ao      = numero_ao,
                objet          = objet,
                montant_estime = montant_estime,
                statut_id      = statut_id,
                type_ao_id     = type_ao_id,
                nature_id      = nature_id,
                createur       = request.user,
            )
            messages.success(request, "Appel d'offres créé avec succès !")
            return redirect('appels_offres:liste_ao')

    return render(request, 'appels_offres/formulaire.html', {
        'statuts': statuts,
        'types'  : types,
        'natures': natures,
    })


@login_required
def detail_ao(request, pk):
    ao = get_object_or_404(AppelOffre, pk=pk)
    return render(request, 'appels_offres/detail.html', {'ao': ao})


@login_required
def modifier_ao(request, pk):
    ao      = get_object_or_404(AppelOffre, pk=pk)
    statuts = Status.objects.all()
    types   = TypeAppelOffre.objects.all()
    natures = NatureAppelOffre.objects.all()

    if request.method == 'POST':
        ao.numero_ao      = request.POST.get('numero_ao')
        ao.objet          = request.POST.get('objet')
        ao.montant_estime = request.POST.get('montant_estime') or None
        ao.statut_id      = request.POST.get('statut')
        ao.type_ao_id     = request.POST.get('type_ao')
        ao.nature_id      = request.POST.get('nature')
        ao.save()
        messages.success(request, "Appel d'offres modifié avec succès !")
        return redirect('appels_offres:detail_ao', pk=pk)

    return render(request, 'appels_offres/formulaire.html', {
        'ao'     : ao,
        'statuts': statuts,
        'types'  : types,
        'natures': natures,
    })


@login_required
def supprimer_ao(request, pk):
    ao = get_object_or_404(AppelOffre, pk=pk)
    if request.method == 'POST':
        ao.delete()
        messages.success(request, "Appel d'offres supprimé.")
        return redirect('appels_offres:liste_ao')
    return render(request, 'appels_offres/confirmer_suppression.html', {'ao': ao})