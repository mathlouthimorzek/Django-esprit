
from django.urls import path
from . import views

urlpatterns = [
    path('', views.Home, name='home'),

    path('rendez-vous/', views.ListRdv, name='liste_rdv'),

    path('detail/<int:pk>/', views.DetailRdv, name='detail_rdv'),

    path('<int:patient_id>/nouveau/', views.PrendreRdv, name='prendre_rdv'),
]
