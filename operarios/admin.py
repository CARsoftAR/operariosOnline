from django.contrib import admin
from .models import OperarioPlanta

@admin.register(OperarioPlanta)
class OperarioPlantaAdmin(admin.ModelAdmin):
    list_display = ('nombre_completo', 'legajo', 'username_sql', 'activo')
    list_editable = ('legajo', 'username_sql', 'activo')
    search_fields = ('nombre_completo', 'legajo', 'username_sql')
    list_filter = ('activo',)
