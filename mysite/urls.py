from django.http import HttpResponse
from django.urls import path

def home(request):
    return HttpResponse("<h1>Bonjour depuis Django sur mon PaaS (changement)  !</h1>")

urlpatterns = [path("", home)]