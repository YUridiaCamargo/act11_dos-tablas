from django.shortcuts import render, get_object_or_404, redirect
from .models import Empleado, Sucursal
from .forms import EmpleadoForm, SucursalForm

# --- Vistas para Empleados ---
def listar_empleados(request):
    empleados = Empleado.objects.all()
    return render(request, 'listar_empleados.html', {'empleados': empleados})

def detalle_empleado(request, empleado_id):
    empleado = get_object_or_404(Empleado, id=empleado_id)
    return render(request, 'detalle_empleado.html', {'empleado': empleado})

def crear_empleado(request):
    if request.method == 'POST':
        form = EmpleadoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('app_muebleria:listar_empleados')
    else:
        form = EmpleadoForm()
    return render(request, 'formulario_empleado.html', {'form': form, 'titulo': 'Registrar Empleado'})

def editar_empleado(request, empleado_id):
    empleado = get_object_or_404(Empleado, id=empleado_id)
    if request.method == 'POST':
        form = EmpleadoForm(request.POST, request.FILES, instance=empleado)
        if form.is_valid():
            form.save()
            return redirect('app_muebleria:detalle_empleado', empleado_id=empleado.id)
    else:
        form = EmpleadoForm(instance=empleado)
    return render(request, 'formulario_empleado.html', {'form': form, 'titulo': 'Editar Empleado'})

def borrar_empleado(request, empleado_id):
    empleado = get_object_or_404(Empleado, id=empleado_id)
    if request.method == 'POST':
        empleado.delete()
        return redirect('app_muebleria:listar_empleados')
    return render(request, 'confirmar_borrar_empleado.html', {'empleado': empleado})

# --- Vistas para Sucursales ---
def listar_sucursales(request):
    sucursales = Sucursal.objects.all()
    return render(request, 'listar_sucursales.html', {'sucursales': sucursales})

def detalle_sucursal(request, sucursal_id):
    sucursal = get_object_or_404(Sucursal, id=sucursal_id)
    return render(request, 'detalle_sucursal.html', {'sucursal': sucursal})

def crear_sucursal(request):
    if request.method == 'POST':
        form = SucursalForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('app_muebleria:listar_sucursales')
    else:
        form = SucursalForm()
    return render(request, 'formulario_sucursal.html', {'form': form, 'titulo': 'Registrar Sucursal'})

def editar_sucursal(request, sucursal_id):
    sucursal = get_object_or_404(Sucursal, id=sucursal_id)
    if request.method == 'POST':
        form = SucursalForm(request.POST, request.FILES, instance=sucursal)
        if form.is_valid():
            form.save()
            return redirect('app_muebleria:detalle_sucursal', sucursal_id=sucursal.id)
    else:
        form = SucursalForm(instance=sucursal)
    return render(request, 'formulario_sucursal.html', {'form': form, 'titulo': 'Editar Sucursal'})

def borrar_sucursal(request, sucursal_id):
    sucursal = get_object_or_404(Sucursal, id=sucursal_id)
    if request.method == 'POST':
        sucursal.delete()
        return redirect('app_muebleria:listar_sucursales')
    return render(request, 'confirmar_borrar_sucursal.html', {'sucursal': sucursal})