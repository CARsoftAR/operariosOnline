import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from operarios.models import OperarioPlanta

legajos_mapping = {
    "Ferreyra Damian Gonzalo": "17",
    "Crepaldi Nahuel C. Alb.": "39",
    "Rodriguez Lucas Gastón": "47",
    "Caceres Fabian": "57",
    "Costa Javier Alejandro": "65",
    "Masera Anibal Ezequiel": "99",
    "Masera Marcos Miguel": "66", # Evitamos colisión con el 65 de Costa
    "Masera Marcos Nicolás": "100",
    "Scarinci Nicolas": "995",
    "Sosa Roberto Carlos": "83",
    "Taborda Daniel German": "46",
    "Fernandez Ezequiel": "48",
    "Darrigran Rodrigo Gaston": "50",
    "Bartet Nicolas Ezequiel": "52"
}

print("Actualizando legajos en la base local SQLite...")

actualizados = 0
for nombre, legajo in legajos_mapping.items():
    try:
        op = OperarioPlanta.objects.get(nombre_completo=nombre)
        op.legajo = legajo
        op.save()
        print(f" -> Actualizado: {nombre} | Legajo: {legajo}")
        actualizados += 1
    except OperarioPlanta.DoesNotExist:
        print(f" ❌ ERROR: No se encontró a {nombre} en la base de datos local.")

print(f"\n✅ Actualización completada: {actualizados} operarios procesados.")
