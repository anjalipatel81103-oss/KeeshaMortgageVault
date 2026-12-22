
from django.shortcuts import render


# Home Page
def home(request):
    return render(request, 'website/home.html')


# Mortgage Options Page
def mortgage_options(request):
    return render(request, 'website/mortgage_options.html')


# Affordability Calculator Page
def calculator(request):
    return render(request, 'website/calculator.html')


# Book Consultation Page
def consultation(request):
    return render(request, 'website/consultation.html')


# Contact Page
def contact(request):
    return render(request, 'website/contact.html')


