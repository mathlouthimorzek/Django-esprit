from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Specialty, Patient


class SpecialtyForm(forms.ModelForm):
    class Meta:
        model = Specialty
        fields = ['name']


class PatientRegisterForm(UserCreationForm):
    class Meta:
        model = Patient
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'national_id',
            'phone',
            'birth_date',
        ]

        widgets = {
            'birth_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }