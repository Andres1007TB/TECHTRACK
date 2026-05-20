from django.contrib import admin
from .models import Cliente, Tecnico, Dispositivo, Cita, Resena

admin.site.register(Cliente)
admin.site.register(Tecnico)
admin.site.register(Dispositivo)
admin.site.register(Cita)
admin.site.register(Resena)
