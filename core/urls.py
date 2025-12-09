# --- core/urls.py ---
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Route all API calls to the 'service_app' urls
    path('api/', include('service_app.urls')),
]