import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from operarios.models import OperarioPlanta

# Listado real a poblar
operarios_list = [
    "Ferreyra Damian Gonzalo",
    "Crepaldi Nahuel C. Alb.",
    "Rodriguez Lucas Gastón",
    "Caceres Fabian",
    "Costa Javier Alejandro",
    "Taborda Daniel German",
    "Sosa Roberto Carlos",
    "Fernandez Ezequiel",
    "Masera Marcos Miguel",
    "Darrigran Rodrigo Gaston",
    "Bartet Nicolas Ezequiel",
    "Masera Anibal Ezequiel",
    "Masera Marcos Nicolás",
    "Scarinci Nicolas"
]

print("Iniciando precarga de operarios locales...")
for nombre in operarios_list:
    # Como desconocemos su identificador exacto de SQL, cargamos el nombre provisoriamente
    # Esto se podrá modificar después en el panel de administrador.
    op, created = OperarioPlanta.objects.get_or_create(
        username_sql=nombre,
        defaults={'nombre_completo': nombre, 'activo': True}
    )
    if created:
        print(f" -> Añadido: {nombre}")

print("\n✅ Precarga finalizada con éxito.")
