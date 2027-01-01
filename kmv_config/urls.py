"""
URL configuration for kmv_config project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('mortgage-options/', include('mortgage.urls')),
    path('', include('website.urls')),
]
