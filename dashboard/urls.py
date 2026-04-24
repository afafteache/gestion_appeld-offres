from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_redirect, name='dashboard'),
    path('fonctionnaire/', views.dashboard_fonctionnaire, name='dashboard_fonctionnaire'),
    path('directeur/', views.dashboard_directeur, name='dashboard_directeur'),
    path('admin-panel/', views.dashboard_admin, name='dashboard_admin'),
]