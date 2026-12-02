from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def Home(request):
    return HttpResponse(
        'Hello, welcome to the Home page!'
    )