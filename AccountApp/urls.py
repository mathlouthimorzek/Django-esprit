from django.urls import path
from .views import AddSpecialtyView, DetailsSpecialty, Home, ListSpecialtyView

urlpatterns = [
    path('home/<str:name>/', Home, name='home'),
    path('specialties/', ListSpecialtyView.as_view(), name='list_specialties'),
    path('specialties/<int:id>/', DetailsSpecialty, name='details_specialty'),
    path('specialty/<int:id>/', DetailsSpecialty, name='details_specialty_legacy'),
    path('specialties/create/', AddSpecialtyView.as_view(), name='createSpecialty'),
    path('specialties/add/', AddSpecialtyView.as_view(), name='add_specialty'),
]
