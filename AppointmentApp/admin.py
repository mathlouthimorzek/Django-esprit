from django.contrib import admin
from django.utils import timezone

from .models import Appointment


# Étape 2A & 2B — Filtre personnalisé par période de rendez-vous
class DateAppointmentFilter(admin.SimpleListFilter):
    title = 'Date de rendez-vous'
    parameter_name = 'appointment_period'

    def lookups(self, request, model_admin):
        return (
            ('today', 'Today'),
            ('upcoming', 'Upcoming'),
            ('past', 'Past'),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == 'today':
            return queryset.filter(appointment_date__date=today)
        elif self.value() == 'upcoming':
            return queryset.filter(appointment_date__date__gt=today)
        elif self.value() == 'past':
            return queryset.filter(appointment_date__date__lt=today)
        return queryset


# Étape 1 — Action en masse (extrait du cours)
@admin.action(description='Confirmer')
def confirmed_appointment(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')


# Vos actions existantes
@admin.action(description='Confirmer les RDV', permissions=['change'])
def mark_as_confirmed(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')


@admin.action(description='Annuler les RDV', permissions=['change'])
def mark_as_cancelled(modeladmin, request, queryset):
    queryset.update(status='CANCELLED')


@admin.register(Appointment)
class AppointmentAdminPerso(admin.ModelAdmin):
    list_display = (
        'id', 'reason', 'status',
        'duration_minutes', 'appointment_date',
        'doctor', 'patient',
    )
    # Étape 2C — Branchement du filtre personnalisé dans list_filter
    list_filter = (
        'status',
        'appointment_date',
        DateAppointmentFilter,
    )
    list_editable = ('status',)
    search_fields = (
        'duration_minutes',
        'doctor__username',
    )
    list_per_page = 2
    ordering = ('appointment_date',)
    # décroissant : ('-appointment_date',)
    fieldsets = (
        ('Appointment Information', {
            'fields': ('reason', 'status')
        }),
        ('Appointment Details', {
            'fields': (
                'duration_minutes',
                'appointment_date', 'doctor', 'patient'
            )
        }),
        ('Non Editable', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    readonly_fields = ('created_at', 'updated_at')
    actions = [mark_as_confirmed, mark_as_cancelled, confirmed_appointment]

    # Étape 3A — Extrait pédagogique (prévu pour un modèle possédant un mot de passe, ex. Doctor / Patient)
    def save_model(self, request, obj, form, change):
         if not change:
             obj.set_password(obj.password)
         super().save_model(request, obj, form, change)