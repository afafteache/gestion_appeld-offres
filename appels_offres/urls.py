from django.urls import path
from . import views

app_name = 'appels_offres'

urlpatterns = [
    path('', views.liste_ao, name='liste_ao'),
    path('creer/', views.creer_ao, name='creer_ao'),
    path('<int:pk>/', views.detail_ao, name='detail_ao'),
    path('<int:pk>/modifier/', views.modifier_ao, name='modifier_ao'),
    path('<int:pk>/supprimer/', views.supprimer_ao, name='supprimer_ao'),
]