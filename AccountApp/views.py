
from django.views.generic import DeleteView, ListView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.urls import reverse_lazy

from AccountApp.forms import SpecialtyForm, PatientRegisterForm
from AppointmentApp.models import Appointment
from .models import Patient, Specialty



# Liste des spécialités
class ListSpecialtyView(ListView):
    model = Specialty
    template_name = 'account/list_specialty.html'
    context_object_name = 'specialties'

class RegisterPatientView(CreateView):
    form_class = PatientRegisterForm
    template_name = 'account/register.html'
    success_url = reverse_lazy('login')

# Ajouter une spécialité
class AddSpecialtyView(CreateView):
    model = Specialty
    template_name = 'account/form.html'
    fields = ['name']
    success_url = reverse_lazy('list_specialties')


# Détails d'une spécialité
@login_required
def DetailsSpecialty(request, id):
    try:
        specialty = Specialty.objects.get(pk=id)
    except Specialty.DoesNotExist:
        raise Http404('Spécialité inexistante')

    return render(
        request,
        'account/details_specialty.html',
        {'specialty': specialty}
    )


# Modifier une spécialité
class UpdateSpecialtyView(UpdateView):
    model = Specialty
    form_class = SpecialtyForm
    template_name = 'account/form.html'
    success_url = reverse_lazy('list_specialties')


# Supprimer une spécialité
class DeleteSpecialtyView(DeleteView):
    model = Specialty
    template_name = 'account/confirm_delete.html'
    success_url = reverse_lazy('list_specialties')


# Liste des patients
class ListPatient(LoginRequiredMixin, ListView):
    model = Patient
    template_name = 'account/liste_patient.html'
    context_object_name = 'patients'


# Liste des rendez-vous d'un patient
class MesRdvs(LoginRequiredMixin, ListView):
    context_object_name = 'listerendezvous'
    template_name = 'account/liste_rendezvous.html'

    def get_queryset(self):
        self.patient = get_object_or_404(
            Patient,
            pk=self.kwargs['user_id']
        )

        return Appointment.objects.filter(
            patient=self.patient
        ).select_related('doctor')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context


# Page d'accueil
def Home(request, name):
    return HttpResponse(f'Hello, {name}!')
