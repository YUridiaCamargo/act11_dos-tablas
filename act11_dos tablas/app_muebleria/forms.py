from django import forms
from .models import Empleado, Sucursal

class EmpleadoForm(forms.ModelForm):
    class Meta:
        model = Empleado
        fields = ['id_empleado', 'nombre', 'edad', 'cargo', 'telefono', 'sueldo', 'foto_empleado']
        labels = {
            'id_empleado': 'ID de Empleado',
            'nombre': 'Nombre Completo',
            'edad': 'Edad',
            'cargo': 'Cargo en Mueblería',
            'telefono': 'Teléfono',
            'sueldo': 'Sueldo',
            'foto_empleado': 'Foto del Empleado',
        }

class SucursalForm(forms.ModelForm):
    class Meta:
        model = Sucursal
        fields = ['id_sucursal', 'telefono', 'direccion', 'num_sucursal', 'encargado', 'codigo_postal', 'foto_sucursal']
        labels = {
            'id_sucursal': 'ID de Sucursal',
            'telefono': 'Teléfono de la Sucursal',
            'direccion': 'Dirección de la Sucursal',
            'num_sucursal': 'Número de Sucursal',
            'encargado': 'Encargado de la Sucursal', # Django automáticamente creará un select para este ForeignKey
            'codigo_postal': 'Código Postal',
            'foto_sucursal': 'Foto de la Sucursal',
        }