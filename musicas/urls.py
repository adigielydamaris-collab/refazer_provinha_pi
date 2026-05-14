from django.urls import path
from . import views

app_name = 'musicas'

urlpatterns = [
    path('lista/', views.lista, name='lista'),
    path('detalhe/', views.detalhe, name='detalhe'),
]