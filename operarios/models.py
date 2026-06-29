from django.db import models

class OperarioPlanta(models.Model):
    # El código de usuario o nombre tal como ficha en la máquina (ej: 'DPADOVANI', 'JMOROCHI')
    username_sql = models.CharField(max_length=50, unique=True, verbose_name="Usuario en SQL Server")
    nombre_completo = models.CharField(max_length=100, verbose_name="Nombre y Apellido")
    legajo = models.CharField(max_length=20, null=True, blank=True, verbose_name="Legajo")
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre_completo

class VTMan(models.Model):
    """
    Modelo de ingeniería inversa para la vista 'V_TMAN'.
    Sistema satélite de solo lectura.
    """
    id_registro = models.BigIntegerField(db_column='IDREGISTRO', primary_key=True)
    fecha = models.DateTimeField(db_column='FECHA')
    idorden = models.BigIntegerField(db_column='IDORDEN', null=True, blank=True)
    operario = models.CharField(max_length=100, db_column='Op_usuario')
    concepto = models.CharField(max_length=150, null=True, blank=True, db_column='CONCEPTO')
    es_interrupcion = models.BooleanField(db_column='Es_interrupcion', default=False)
    maquinad = models.CharField(max_length=150, null=True, blank=True, db_column='MaquinaD')
    hora_d = models.DateTimeField(null=True, blank=True, db_column='HORA_D')
    operacion = models.CharField(max_length=150, null=True, blank=True, db_column='OPERACION')
    detalle = models.CharField(max_length=255, null=True, blank=True, db_column='Op_detalle')
    observacion = models.CharField(max_length=255, null=True, blank=True, db_column='OBS')

    class Meta:
        # REGLA CRÍTICA DE SEGURIDAD: 
        # managed = False asegura que Django no intente crear, modificar o eliminar la tabla/vista.
        managed = False
        db_table = 'V_TMAN'

    def __str__(self):
        return f"{self.operario} - {self.fecha}"
