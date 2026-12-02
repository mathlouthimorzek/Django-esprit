from django.contrib import admin
from django.utils import timezone

from .models import Appointment


class DateAppointmentFilter(admin.SimpleListFilter):
    title = "Date de rendez-vous"
    parameter_name = "appointment_period"

    def lookups(self, request, model_admin):
        return (
            ("today", "Today"),
            ("upcoming", "Upcoming"),
            ("past", "Past"),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == "today":
            return queryset.filter(appointment_date__date=today)
        if self.value() == "upcoming":
            return queryset.filter(appointment_date__date__gt=today)
        if self.value() == "past":
            return queryset.filter(appointment_date__date__lt=today)
        return queryset


@admin.action(description="Confirmer les RDV", permissions=["change"])
def mark_as_confirmed(modeladmin, request, queryset):
    queryset.update(status=Appointment.Status.CONFIRMED)


@admin.action(description="Annuler les RDV", permissions=["change"])
def mark_as_cancelled(modeladmin, request, queryset):
    queryset.update(status=Appointment.Status.CANCELLED)


@admin.register(Appointment)
class AppointmentAdminPerso(admin.ModelAdmin):
    list_display = (
        "id",
        "reason",
        "status",
        "duration_minutes",
        "appointment_date",
        "doctor",
        "patient",
    )
    list_filter = ("status", DateAppointmentFilter)
    list_editable = ("status",)
    search_fields = ("reason", "doctor__username", "patient__username")
    list_per_page = 2
    ordering = ("appointment_date",)
    readonly_fields = ("created_at", "updated_at")
    actions = [mark_as_confirmed, mark_as_cancelled]
    fieldsets = (
        ("Appointment Information", {"fields": ("reason", "status")}),
        (
            "Appointment Details",
            {
                "fields": (
                    "duration_minutes",
                    "appointment_date",
                    "doctor",
                    "patient",
                )
            },
        ),
        ("Non Editable", {"fields": ("created_at", "updated_at")}),
    )
