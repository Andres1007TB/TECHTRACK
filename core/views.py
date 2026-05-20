from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Cliente, Tecnico, Dispositivo, Cita, Resena
from .forms import RegistroClienteForm
from django.db.models import Avg

def index(request):
    return render(request, 'core/index.html')

def register_cliente(request):
    if request.method == 'POST':
        form = RegistroClienteForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )
            Cliente.objects.create(user=user, telefono=form.cleaned_data['telefono'])
            login(request, user)
            messages.success(request, 'Cuenta creada con éxito. ¡Bienvenido!')
            return redirect('cliente_dashboard')
    else:
        form = RegistroClienteForm()
    return render(request, 'core/register_cliente.html', {'form': form})

@login_required
def cliente_dashboard(request):
    try:
        cliente = request.user.cliente
    except Cliente.DoesNotExist:
        return redirect('index')
    
    dispositivos = Dispositivo.objects.filter(cliente=cliente)
    citas = Cita.objects.filter(cliente=cliente)
    return render(request, 'core/cliente_dashboard.html', {'dispositivos': dispositivos, 'citas': citas})

@login_required
def agendar_cita(request):
    try:
        cliente = request.user.cliente
    except Cliente.DoesNotExist:
        return redirect('index')

    if request.method == 'POST':
        tipo_dispositivo = request.POST.get('tipo_dispositivo')
        marca = request.POST.get('marca')
        modelo = request.POST.get('modelo')
        detalle = request.POST.get('detalle')
        tecnico_id = request.POST.get('tecnico')
        fecha_hora = request.POST.get('fecha_hora')

        tecnico = get_object_or_404(Tecnico, id=tecnico_id)

        dispositivo = Dispositivo.objects.create(
            cliente=cliente, tecnico=tecnico, tipo_dispositivo=tipo_dispositivo,
            marca=marca, modelo=modelo, detalle_arreglo=detalle
        )

        Cita.objects.create(cliente=cliente, tecnico=tecnico, dispositivo=dispositivo, fecha_hora=fecha_hora)
        messages.success(request, 'Cita agendada con éxito.')
        return redirect('cliente_dashboard')

    tecnicos = Tecnico.objects.all()
    return render(request, 'core/agendar_cita.html', {'tecnicos': tecnicos})

@login_required
def calificar_tecnico(request, dispositivo_id):
    dispositivo = get_object_or_404(Dispositivo, id=dispositivo_id, cliente=request.user.cliente)
    if request.method == 'POST':
        calificacion = int(request.POST.get('calificacion'))
        comentario = request.POST.get('comentario', '')
        Resena.objects.create(tecnico=dispositivo.tecnico, cliente=request.user.cliente, dispositivo=dispositivo, calificacion=calificacion, comentario=comentario)
        messages.success(request, 'Calificación enviada.')
        return redirect('cliente_dashboard')
    return render(request, 'core/calificar_tecnico.html', {'dispositivo': dispositivo})

@login_required
def tecnico_dashboard(request):
    try:
        tecnico = request.user.tecnico
    except Tecnico.DoesNotExist:
        return redirect('index')
        
    citas = Cita.objects.filter(tecnico=tecnico).order_by('fecha_hora')
    dispositivos = Dispositivo.objects.filter(tecnico=tecnico)
    promedio_calificacion = Resena.objects.filter(tecnico=tecnico).aggregate(Avg('calificacion'))['calificacion__avg'] or 0
    
    rango_estrella = 'bronce'
    if promedio_calificacion >= 8: rango_estrella = 'dorada'
    elif promedio_calificacion >= 5: rango_estrella = 'plateada'
        
    return render(request, 'core/tecnico_dashboard.html', {'citas': citas, 'dispositivos': dispositivos, 'promedio': round(promedio_calificacion, 1), 'estrella': rango_estrella})

@login_required
def actualizar_dispositivo(request, dispositivo_id):
    try:
        tecnico = request.user.tecnico
    except Tecnico.DoesNotExist:
        return redirect('index')
    dispositivo = get_object_or_404(Dispositivo, id=dispositivo_id, tecnico=tecnico)
    if request.method == 'POST':
        dispositivo.estado = request.POST.get('estado')
        tiempo = request.POST.get('tiempo_estimado')
        if tiempo: dispositivo.tiempo_estimado_entrega = tiempo
        dispositivo.save()
        messages.success(request, 'Dispositivo actualizado.')
        return redirect('tecnico_dashboard')
    return render(request, 'core/actualizar_dispositivo.html', {'dispositivo': dispositivo})

@login_required
def login_redirect(request):
    if hasattr(request.user, 'cliente'): return redirect('cliente_dashboard')
    if hasattr(request.user, 'tecnico'): return redirect('tecnico_dashboard')
    if request.user.is_superuser: return redirect('/admin/')
    return redirect('index')
