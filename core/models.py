from django.db import models
from django.contrib.auth.models import User

class Cliente(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    telefono = models.CharField(max_length=20)

    def __str__(self):
        return self.user.get_full_name() or self.user.username

class Tecnico(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.user.get_full_name() or self.user.username

class Dispositivo(models.Model):
    ESTADOS = (
        ('En tienda', 'En tienda'),
        ('En proceso', 'En proceso'),
        ('Finalizado', 'Finalizado'),
        ('Retirado', 'Retirado'),
    )

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='dispositivos')
    tecnico = models.ForeignKey(Tecnico, on_delete=models.SET_NULL, null=True, blank=True, related_name='dispositivos_asignados')
    tipo_dispositivo = models.CharField(max_length=50) # e.g., celular, computadora
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    detalle_arreglo = models.TextField()
    estado = models.CharField(max_length=20, choices=ESTADOS, default='En tienda')
    fecha_ingreso = models.DateTimeField(auto_now_add=True)
    tiempo_estimado_entrega = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.tipo_dispositivo} {self.marca} {self.modelo} - {self.cliente}"

class Cita(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    tecnico = models.ForeignKey(Tecnico, on_delete=models.SET_NULL, null=True, blank=True)
    dispositivo = models.ForeignKey(Dispositivo, on_delete=models.CASCADE, null=True, blank=True)
    fecha_hora = models.DateTimeField()
    
    def __str__(self):
        return f"Cita: {self.cliente} - {self.fecha_hora}"

class Resena(models.Model):
    tecnico = models.ForeignKey(Tecnico, on_delete=models.CASCADE, related_name='resenas')
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    dispositivo = models.ForeignKey(Dispositivo, on_delete=models.CASCADE)
    calificacion = models.IntegerField() # 0 to 10
    comentario = models.TextField(blank=True)
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Reseña para {self.tecnico} por {self.cliente} - {self.calificacion}/10"
