from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render

def dashboard(request):
    return render(request, 'dashboard.html')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', dashboard, name='dashboard'),
    path('app/', include('musicas.urls', namespace='musicas')),
]