
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('mortgage-options/', views.mortgage_options, name='mortgage_options'),

    path('calculator/', views.calculator, name='calculator'),

    path('consultation/', views.consultation, name='consultation'),

    path('contact/', views.contact, name='contact'),
]


