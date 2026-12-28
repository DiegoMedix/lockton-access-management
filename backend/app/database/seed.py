from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.models.menu import Menu
from app.models.role import Role
from app.models.user import User
from app.models.user_menu import UserMenu


def seed_initial_data(db: Session) -> None:
    """Inicializa roles, menús y usuarios de demostración de forma idempotente."""
    admin_role = db.scalar(select(Role).where(Role.name == "ADMIN"))
    if not admin_role:
        admin_role = Role(name="ADMIN", description="Administrador del sistema con acceso total")
        db.add(admin_role)

    user_role = db.scalar(select(Role).where(Role.name == "USER"))
    if not user_role:
        user_role = Role(name="USER", description="Usuario estándar con acceso limitado a menús asignados")
        db.add(user_role)

    db.flush()

    default_menus = [
        {
            "name": "Dashboard",
            "description": "Panel principal con indicadores del sistema",
            "route": "/dashboard",
            "icon": "LayoutDashboard",
        },
        {
            "name": "Gestión de usuarios",
            "description": "Administración de cuentas, estados y roles",
            "route": "/users",
            "icon": "Users",
        },
        {
            "name": "Administración de menús",
            "description": "Catálogo de menús y asignación de permisos",
            "route": "/menus",
            "icon": "ShieldCheck",
        },
        {
            "name": "Reportes",
            "description": "Consulta de reportes y registros de auditoría",
            "route": "/reports",
            "icon": "FileBarChart",
        },
    ]

    menus_by_route = {}
    for item in default_menus:
        menu = db.scalar(select(Menu).where(Menu.route == item["route"]))
        if not menu:
            menu = Menu(**item, is_active=True)
            db.add(menu)
            db.flush()
        menus_by_route[item["route"]] = menu

    default_users = [
        {
            "full_name": "Administrador del Sistema",
            "username": "admin",
            "email": "admin@lockton.local",
            "password": "Admin123*",
            "role": admin_role,
            "routes": ["/dashboard", "/users", "/menus", "/reports"],
        },
        {
            "full_name": "Diego Medina",
            "username": "diego",
            "email": "diego@lockton.local",
            "password": "Diego123*",
            "role": user_role,
            "routes": ["/dashboard", "/reports"],
        },
        {
            "full_name": "Usuario Estándar Dos",
            "username": "usuario2",
            "email": "usuario2@lockton.local",
            "password": "Usuario123*",
            "role": user_role,
            "routes": ["/dashboard"],
        },
    ]

    for u_data in default_users:
        user = db.scalar(select(User).where(User.username == u_data["username"]))
        if not user:
            user = User(
                full_name=u_data["full_name"],
                username=u_data["username"],
                email=u_data["email"],
                password_hash=hash_password(u_data["password"]),
                role_id=u_data["role"].id,
                is_active=True,
            )
            db.add(user)
            db.flush()

            for route in u_data["routes"]:
                menu = menus_by_route[route]
                db.add(UserMenu(user_id=user.id, menu_id=menu.id, assigned_by=user.id))

    db.commit()
