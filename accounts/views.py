from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .decorators import admin_required
from .models import Profil


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard:redirect')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            if user.profil.est_actif:
                login(request, user)
                messages.success(request, f"Bienvenue {user.get_full_name() or user.username} !")
                return redirect('dashboard:redirect')
            else:
                messages.error(request, "Votre compte est désactivé.")
        else:
            messages.error(request, "Nom d'utilisateur ou mot de passe incorrect.")

    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    messages.info(request, "Vous avez été déconnecté.")
    return redirect('accounts:login')


# ==========================================
# GESTION DES UTILISATEURS
# ==========================================

@admin_required
def liste_utilisateurs(request):
    utilisateurs = User.objects.select_related('profil').order_by('-date_joined')
    return render(request, 'accounts/liste_utilisateurs.html', {
        'utilisateurs': utilisateurs,
        'total': utilisateurs.count(),
        'actifs': utilisateurs.filter(profil__est_actif=True).count(),
    })


@admin_required
def creer_utilisateur(request):
    if request.method == 'POST':
        username  = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name  = request.POST.get('last_name')
        email     = request.POST.get('email')
        password  = request.POST.get('password')
        role      = request.POST.get('role', 'fonctionnaire')
        telephone = request.POST.get('telephone', '')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Ce nom d'utilisateur existe déjà.")
        else:
            user = User.objects.create_user(
                username=username,
                first_name=first_name,
                last_name=last_name,
                email=email,
                password=password,
            )
            Profil.objects.create(
                user=user,
                role=role,
                telephone=telephone,
                est_actif=True,
            )
            messages.success(request, f"Utilisateur {username} créé avec succès.")
            return redirect('accounts:liste_utilisateurs')

    return render(request, 'accounts/form_utilisateur.html', {
        'action': 'Créer',
        'roles': [('admin', 'Administrateur'), ('directeur', 'Directeur'), ('fonctionnaire', 'Fonctionnaire')],
    })


@admin_required
def detail_utilisateur(request, user_id):
    user = get_object_or_404(User, pk=user_id)
    return render(request, 'accounts/detail_utilisateur.html', {'u': user})


@admin_required
def modifier_utilisateur(request, user_id):
    user = get_object_or_404(User, pk=user_id)

    if request.method == 'POST':
        user.first_name = request.POST.get('first_name', user.first_name)
        user.last_name  = request.POST.get('last_name',  user.last_name)
        user.email      = request.POST.get('email',      user.email)
        user.save()

        profil = user.profil
        profil.role      = request.POST.get('role', profil.role)
        profil.telephone = request.POST.get('telephone', profil.telephone)
        profil.save()

        password = request.POST.get('password')
        if password:
            user.set_password(password)
            user.save()

        messages.success(request, "Utilisateur mis à jour.")
        return redirect('accounts:liste_utilisateurs')

    return render(request, 'accounts/form_utilisateur.html', {
        'action': 'Modifier',
        'u': user,
        'roles': [('admin', 'Administrateur'), ('directeur', 'Directeur'), ('fonctionnaire', 'Fonctionnaire')],
    })


@admin_required
def toggle_utilisateur(request, user_id):
    """Active ou désactive un compte."""
    user = get_object_or_404(User, pk=user_id)
    if user == request.user:
        messages.error(request, "Vous ne pouvez pas désactiver votre propre compte.")
    else:
        profil = user.profil
        profil.est_actif = not profil.est_actif
        profil.save()
        etat = "activé" if profil.est_actif else "désactivé"
        messages.success(request, f"Compte {user.username} {etat}.")
    return redirect('accounts:liste_utilisateurs')