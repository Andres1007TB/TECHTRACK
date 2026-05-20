import os
import django

# Configuración de Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "techtrack.settings")
django.setup()

from django.contrib.auth.models import User
from core.models import Tecnico

def setup():
    print("--- Iniciando configuración de TechTrack ---")
    
    # 1. Crear Administradores
    admins = [
        ("diegogracias2", "diegoblack"),
        ("andresuribe1", "andresito"),
    ]
    for username, password in admins:
        if not User.objects.filter(username=username).exists():
            User.objects.create_superuser(username=username, email=f"{username}@techtrack.com", password=password)
            print(f"OK: Admin '{username}' creado.")
        else:
            u = User.objects.get(username=username)
            u.set_password(password)
            u.is_superuser = True
            u.is_staff = True
            u.save()
            print(f"OK: Admin '{username}' actualizado.")

    # 2. Crear Técnicos
    tecnicos_list = [
        ("boyacagirlsandy", "sebasg"),
        ("andrewwarzone", "sebasg2"),
        ("diegoferxxo", "africanos"),
        ("andresito", "furialuminosa"),
    ]
    
    for username, password in tecnicos_list:
        # Crear o actualizar usuario
        user, created = User.objects.get_or_create(username=username)
        user.set_password(password)
        user.save()
        
        # Crear perfil de Técnico si no existe
        tecnico_profile, t_created = Tecnico.objects.get_or_create(user=user)
        
        status = "creado" if t_created else "ya existía"
        print(f"OK: Técnico '{username}' {status} correctamente.")

    print("--- Configuración finalizada con éxito ---")
    print("Ahora puedes iniciar el servidor y verás los técnicos en el menú.")

if __name__ == "__main__":
    setup()
