from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .views import AddSpecialtyView, DeleteSpecialtyView, DetailsSpecialty, Home, ListPatient, ListSpecialtyView, MesRdvs, UpdateSpecialtyView

urlpatterns = [
    path('home/<str:name>/', Home, name='home'),
    path('specialties/', ListSpecialtyView.as_view(), name='list_specialties'),
    path('specialties/<int:id>/', DetailsSpecialty, name='details_specialty'),
    path('specialty/<int:id>/', DetailsSpecialty, name='details_specialty_legacy'),
    path('specialties/create/', AddSpecialtyView.as_view(), name='createSpecialty'),
    path('specialties/add/', AddSpecialtyView.as_view(), name='add_specialty'),
    path('specialties/<int:pk>/update/',UpdateSpecialtyView.as_view(),name='updateSpecialty'),
    path('specialties/<int:pk>/delete/',
     DeleteSpecialtyView.as_view(),
     name='deleteSpecialty'),
    path('patients/', ListPatient.as_view(),name='listepatients'),
    path('patients/<int:user_id>/rendezvous',MesRdvs.as_view(),name='listeRendezVousByPatient'),
    path('login/', LoginView.as_view(template_name='account/login_form.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]
