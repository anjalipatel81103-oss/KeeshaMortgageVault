from django.urls import path
from . import views

urlpatterns = [
    path('', views.mortgage_list, name='mortgage_list'),
    path('<int:pk>/', views.mortgage_detail, name='mortgage_detail'),
]
