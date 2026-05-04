from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.redirect_dashboard, name='redirect'),
    path('admin/', views.admin_dashboard, name='admin'),
    path('directeur/', views.directeur_dashboard, name='directeur'),
    path('fonctionnaire/', views.fonctionnaire_dashboard, name='fonctionnaire'),
]