import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.db import connections

def probar_datos_online():
    # Probamos con un par de legajos que sabemos que están activos ahora: 17, 57, 39, 65
    legajos_test = ['17', '57', '39', '65']
    
    print("--- INICIANDO TEST DE LECTURA SQL SERVER ---")
    with connections['production_db'].cursor() as cursor:
        # Usamos los nombres reales de las columnas revelados en volcados anteriores 
        # (MaquinaD, Op_detalle, FECHA y OBS)
        query = """
            SELECT MaquinaD, CONCEPTO, Op_detalle, FECHA, OBS 
            FROM V_TMAN 
            WHERE CAST(FECHA AS DATE) = CAST(GETDATE() AS DATE)
        """
        try:
            cursor.execute(query)
            rows = cursor.fetchall()
            
            if not rows:
                print("No se encontraron registros de fichadas para el día de hoy.")
                return
                
            print(f"Se encontraron {len(rows)} registros totales hoy. Analizando legajos objetivo...")
            matched = False
            for row in rows:
                maquina, concepto, detalle, inicio, observacion = row
                
                # Verificamos si el concepto empieza con alguno de nuestros legajos de prueba
                if any(str(concepto).strip().startswith(leg) for leg in legajos_test):
                    matched = True
                    print(f"\n[MATCH] Operario: {concepto}")
                    print(f" -> Máquina: {maquina}")
                    print(f" -> Detalle/Tarea: {detalle}")
                    print(f" -> Inicio: {inicio}")
                    print(f" -> COLUMNA OBSERVACION: '{observacion}'  <--- [¡ESTE DATO QUEREMOS VER!] ")
            
            if not matched:
                print("\n[ALERTA] Ningún legajo objetivo hizo 'match'.")
                print("Estos son los primeros 10 'CONCEPTOS' que el ERP registró hoy:")
                for row in rows[:10]:
                    print(f" - '{row[1]}' (OBS: '{row[4]}')")
        except Exception as e:
            print(f"Error SQL al consultar: {e}")

if __name__ == '__main__':
    probar_datos_online()
