from django.urls import path
from .views import listar_operarios_status

urlpatterns = [
    path('', listar_operarios_status, name='listar_operarios_status'),
]
