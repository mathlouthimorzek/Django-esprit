from django.views.generic import ListView
from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.views.generic import CreateView
from django.urls import reverse_lazy

from .models import Specialty

class ListSpecialtyView(ListView):
    model = Specialty
    template_name = 'account/list_specialty.html'
    context_object_name = 'specialties'

class AddSpecialtyView(CreateView):
    model = Specialty
    template_name = 'account/form.html'
    fields = ['name']
    success_url = reverse_lazy('list_specialties')


def DetailsSpecialty(request, id):
    try:
        specialty = Specialty.objects.get(pk=id)
    except Specialty.DoesNotExist:
        raise Http404('Spécialité inexistante')
    return render(request,
        'account/details_specialty.html',
        {'specialty': specialty})


def Home(request, name):
    return HttpResponse(f'Hello, {name}!')