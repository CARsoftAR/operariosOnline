import datetime
from django.http import JsonResponse
from django.shortcuts import render
from django.utils import timezone
from django.db import connections

from .models import OperarioPlanta

def debug_connection():
    conn = connections['production_db']
    print(f"DEBUG: Database engine: {conn.vendor}")
    print(f"DEBUG: Database name: {conn.settings_dict['NAME']}")
    print(f"DEBUG: Database host: {conn.settings_dict['HOST']}")
    print(f"DEBUG: Database user: {conn.settings_dict['USER']}")
    print(f"DEBUG: Database driver: {conn.settings_dict['OPTIONS'].get('driver', 'N/A')}")

def dashboard_html(request):
    return render(request, 'operarios_status.html')

def listar_operarios_status(request):
    now = timezone.now()

    # 1. EJECUCIÓN
    debug_connection()
    query = """
    SELECT
        T54.FECHA,
        T54.OBS,
        T54.IDORDEN,
        T50.Descri,
        T50.Formula,
        T50.Detalle,
        T54.IDCONCEPTO,
        T10.MaquinaD
    FROM TMAN054 T54
    INNER JOIN TMAN050 T50 ON T54.SUCURSAL = T50.Sucursal AND T54.IDORDEN = T50.IdOrden
    INNER JOIN TMAN010 T10 ON T10.IdMaquina = T54.IDMAQUINA
    WHERE T54.OBS = 'ONLINE'
    """

    rows = []
    try:
        with connections['production_db'].cursor() as cursor:
            cursor.execute(query)
            rows = cursor.fetchall()
    except Exception as e:
        print(f"Error SQL: {e}")
        import traceback
        traceback.print_exc()

    # 2. DIAGNÓSTICO DE CAJA NEGRA
    print(f"DEBUG: Cantidad de filas devueltas por SQL: {len(rows)}")
    for i, f in enumerate(rows):
        print(f"DEBUG FILA {i}: [0]={f[0]} [3]={f[3]} [5]={f[5]} [6]={f[6]} [7]={f[7]}")

    # 3. LÓGICA DE CRUCE SEGURA
    resultado_final = []
    operarios_locales = OperarioPlanta.objects.filter(activo=True)

    for operario in operarios_locales:
        legajo_local = str(operario.legajo).strip()
        match_encontrado = False

        for fila in rows:
            legajo_erp = str(fila[6]).strip()

            if legajo_local == legajo_erp:
                operario_data = {
                    "nombre": operario.nombre_completo,
                    "status": "ONLINE",
                    "maquina": str(fila[7]),
                    "tarea": str(fila[5]),
                    "id_orden": str(fila[2]),
                    "fecha": str(fila[0])
                }
                match_encontrado = True
                resultado_final.append(operario_data)
                break

        if not match_encontrado:
            resultado_final.append({
                "nombre": operario.nombre_completo,
                "status": "OFFLINE",
                "maquina": "---",
                "tarea": "---",
                "id_orden": "---",
                "fecha": "---"
            })

    # 4. RETORNO
    resultado_final.sort(key=lambda x: (x["status"] != "ONLINE", x["nombre"]))
    return JsonResponse({"operarios": resultado_final, "timestamp": now.isoformat()})
