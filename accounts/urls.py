from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('login/',  views.login_view,  name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Gestion des utilisateurs (admin seulement)
    path('utilisateurs/',              views.liste_utilisateurs,  name='liste_utilisateurs'),
    path('utilisateurs/nouveau/',      views.creer_utilisateur,   name='creer_utilisateur'),
    path('utilisateurs/<int:user_id>/',        views.detail_utilisateur,  name='detail_utilisateur'),
    path('utilisateurs/<int:user_id>/modifier/', views.modifier_utilisateur, name='modifier_utilisateur'),
    path('utilisateurs/<int:user_id>/toggle/',   views.toggle_utilisateur,   name='toggle_utilisateur'),
]