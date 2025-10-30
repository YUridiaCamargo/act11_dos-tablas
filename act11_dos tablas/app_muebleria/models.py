from django.db import models

class Empleado(models.Model):
    id_empleado = models.CharField(max_length=10, unique=True, help_text="ID único del empleado de la mueblería")
    nombre = models.CharField(max_length=100)
    edad = models.IntegerField()
    cargo = models.CharField(max_length=100, help_text="Ej: Vendedor, Montador, Gerente, Diseñador")
    telefono = models.CharField(max_length=15, blank=True, null=True)
    sueldo = models.DecimalField(max_digits=10, decimal_places=2)
    foto_empleado = models.ImageField(upload_to='img_empleados_muebleria/', blank=True, null=True)

    def __str__(self):
        return f"{self.nombre} ({self.cargo})"

    class Meta:
        verbose_name = "Empleado de Mueblería"
        verbose_name_plural = "Empleados de Mueblería"

class Sucursal(models.Model):
    id_sucursal = models.CharField(max_length=10, unique=True, help_text="ID único de la sucursal de la mueblería")
    telefono = models.CharField(max_length=15, blank=True, null=True)
    direccion = models.CharField(max_length=200)
    num_sucursal = models.IntegerField(help_text="Número de la sucursal (ej. Sucursal 1, Sucursal 2)")
    # CAMBIO: 'encargado' ahora es un ForeignKey a Empleado
    encargado = models.ForeignKey(
        Empleado,
        on_delete=models.SET_NULL, # Si el empleado es borrado, se establece en NULL
        blank=True,
        null=True,
        related_name='sucursales_a_cargo', # Para acceder desde Empleado
        help_text="Empleado responsable de esta sucursal"
    )
    codigo_postal = models.CharField(max_length=10, blank=True, null=True)
    foto_sucursal = models.ImageField(upload_to='img_sucursales_muebleria/', blank=True, null=True)

    def __str__(self):
        return f"Sucursal {self.num_sucursal} - {self.direccion}"

    class Meta:
        verbose_name = "Sucursal de Mueblería"
        verbose_name_plural = "Sucursales de Mueblería"