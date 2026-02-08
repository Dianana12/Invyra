#!/usr/bin/env python3
"""
Script para inicializar datos por defecto en la base de datos.
Agrega roles iniciales al sistema.
"""

from app.database.config import SessionLocal
from app.models import Role

def init_roles():
    """Crea los roles por defecto en la base de datos"""
    db = SessionLocal()
    
    roles_data = [
        {"name": "admin", "description": "Administrador del sistema con acceso total"},
        {"name": "manager", "description": "Gerente con permisos de lectura y creación"},
        {"name": "employee", "description": "Empleado con permisos básicos"},
        {"name": "viewer", "description": "Visualizador solo de lectura"},
    ]
    
    try:
        for role_data in roles_data:
            existing = db.query(Role).filter(Role.name == role_data["name"]).first()
            if not existing:
                new_role = Role(
                    name=role_data["name"],
                    description=role_data["description"]
                )
                db.add(new_role)
                print(f"✓ Rol '{role_data['name']}' creado")
            else:
                print(f"⚠ Rol '{role_data['name']}' ya existe")
        
        db.commit()
        print("\n✓ Inicialización de roles completada")
    except Exception as e:
        db.rollback()
        print(f"✗ Error al inicializar roles: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    init_roles()
