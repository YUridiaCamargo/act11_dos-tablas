from django.urls import path
from . import views

app_name = 'app_muebleria' # Renombrado aquí

urlpatterns = [
    # URLs para Empleados
    path('', views.listar_empleados, name='listar_empleados'), # Página de inicio por defecto
    path('empleados/', views.listar_empleados, name='listar_empleados'),
    path('empleados/<int:empleado_id>/', views.detalle_empleado, name='detalle_empleado'),
    path('empleados/crear/', views.crear_empleado, name='crear_empleado'),
    path('empleados/editar/<int:empleado_id>/', views.editar_empleado, name='editar_empleado'),
    path('empleados/borrar/<int:empleado_id>/', views.borrar_empleado, name='borrar_empleado'),

    # URLs para Sucursales
    path('sucursales/', views.listar_sucursales, name='listar_sucursales'),
    path('sucursales/<int:sucursal_id>/', views.detalle_sucursal, name='detalle_sucursal'),
    path('sucursales/crear/', views.crear_sucursal, name='crear_sucursal'),
    path('sucursales/editar/<int:sucursal_id>/', views.editar_sucursal, name='editar_sucursal'),
    path('sucursales/borrar/<int:sucursal_id>/', views.borrar_sucursal, name='borrar_sucursal'),
]