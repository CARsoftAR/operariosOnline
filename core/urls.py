from django.contrib import admin
from django.urls import path
from operarios.views import listar_operarios_status, dashboard_html

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', dashboard_html, name='operarios_status_raiz'),  # Interfaz HTML
    path('api/v1/', listar_operarios_status, name='operarios_status_api'), # Endpoint JSON
]
