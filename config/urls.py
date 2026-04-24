from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('dashboard/', include('dashboard.urls')),        # ← manquait
    path('appels-offres/', include('appels_offres.urls')),
    path('', include('dashboard.urls')),                  # ← page d'accueil
]