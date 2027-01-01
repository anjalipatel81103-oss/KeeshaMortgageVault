from django.shortcuts import render, get_object_or_404
from .models import MortgageOption


def mortgage_list(request):
    options = MortgageOption.objects.filter(is_active=True).order_by('display_order')
    return render(request, 'mortgage/mortgage_list.html', {'options': options})


def mortgage_detail(request, pk):
    option = get_object_or_404(MortgageOption, pk=pk, is_active=True)
    return render(request, 'mortgage/mortgage_detail.html', {'option': option})
