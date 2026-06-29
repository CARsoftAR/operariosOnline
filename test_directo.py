import os
import django
from django.db import connections

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

def test_crudo():
    query = """
    SELECT DISTINCT T54.FECHA, T54.OBS, T54.IDORDEN, T50.Descri, T50.Formula, T50.Detalle, T54.IDCONCEPTO, T14.CONCEPTO
    FROM TMAN054 T54
    INNER JOIN TMAN050 T50 ON T54.SUCURSAL = T50.Sucursal AND T54.IDORDEN = T50.IdOrden
    INNER JOIN tman050 T502 ON T502.IdOrden = T50.MSTNMBR
    INNER JOIN TMAN014 T14 ON T14.IDCONCEPTO = T54.IDCONCEPTO
    INNER JOIN TMAN010 T10 ON T10.IdMaquina = T54.IDMAQUINA
    INNER JOIN TMAN008 T8 ON T8.IDOPERACION = T54.IDOPERACION
    LEFT JOIN TMAN002 T2 ON T2.ARTICULOH = T50.ARTICULO AND T2.FORMULA = T50.FORMULA AND T2.ArticuloP = T502.Articulo
    WHERE T54.OBS = 'ONLINE'
    """
    
    with connections['production_db'].cursor() as cursor:
        cursor.execute(query)
        rows = cursor.fetchall()
        print(f"--- RESULTADO CRUDO: {len(rows)} filas encontradas ---")
        for i, row in enumerate(rows):
            print(f"Fila {i}: {row}")

if __name__ == '__main__':
    test_crudo()
