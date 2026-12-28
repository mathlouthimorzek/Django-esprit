
from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Appointment
from .forms import AppointmentForm
from AccountApp.models import Patient


def Home(request):
    return HttpResponse('Hello, welcome to the Home page!')


# Liste des rendez-vous
def ListRdv(request):
    rdvs = Appointment.objects.all()

    return render(request, 'appointment/liste_rdv.html', {
        'rdvs': rdvs
    })


# Détails d'un rendez-vous
def DetailRdv(request, pk):
    rdv = get_object_or_404(Appointment, pk=pk)

    return render(request, 'appointment/detail_rdv.html', {
        'rdv': rdv
    })


# Prendre un rendez-vous
def PrendreRdv(request, patient_id):

    patient = get_object_or_404(Patient, pk=patient_id)

    if request.method == 'POST':
        form = AppointmentForm(request.POST)

        if form.is_valid():
            rdv = form.save(commit=False)
            rdv.patient = patient
            rdv.status = Appointment.Status.PENDING
            rdv.save()

            return redirect('mes_rdv', patient_id=patient.id)

    else:
        form = AppointmentForm()

    return render(request, 'appointment/prendre_rdv.html', {
        'form': form,
        'patient': patient
    })
