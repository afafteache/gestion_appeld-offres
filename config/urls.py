from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('dashboard/', include('dashboard.urls', namespace='dashboard')),
    path('appels-offres/', include('appels_offres.urls', namespace='appels_offres')),
    path('', lambda request: redirect('/accounts/login/'), name='home'),  # URL directe
]