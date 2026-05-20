from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('register/', views.register_cliente, name='register_cliente'),
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='index'), name='logout'),
    
    path('cliente/dashboard/', views.cliente_dashboard, name='cliente_dashboard'),
    path('cliente/agendar/', views.agendar_cita, name='agendar_cita'),
    path('cliente/calificar/<int:dispositivo_id>/', views.calificar_tecnico, name='calificar_tecnico'),
    
    path('tecnico/dashboard/', views.tecnico_dashboard, name='tecnico_dashboard'),
    path('tecnico/actualizar/<int:dispositivo_id>/', views.actualizar_dispositivo, name='actualizar_dispositivo'),
]
