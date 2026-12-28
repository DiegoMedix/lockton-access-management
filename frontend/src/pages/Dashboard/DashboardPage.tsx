import React, { useEffect, useState } from "react";
import { CheckCircle2, Layers, ShieldCheck, Users } from "lucide-react";
import { useAuth } from "../../contexts/AuthContext";
import { menuService, userService } from "../../services/api";

export const DashboardPage: React.FC = () => {
  const { user, menus } = useAuth();
  const [totalUsers, setTotalUsers] = useState<number | null>(null);
  const [activeUsers, setActiveUsers] = useState<number | null>(null);
  const [totalMenus, setTotalMenus] = useState<number>(0);

  useEffect(() => {
    const loadStats = async () => {
      try {
        const allMenus = await menuService.list();
        setTotalMenus(allMenus.length);
        if (user?.role.name === "ADMIN") {
          const users = await userService.list();
          setTotalUsers(users.length);
          setActiveUsers(users.filter((u) => u.is_active).length);
        }
      } catch {
        // Silencioso para usuarios sin permisos administrativos
      }
    };
    void loadStats();
  }, [user]);

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-[#0B2545]">Bienvenido, {user?.full_name}</h2>
        <p className="text-sm text-slate-500">
          Resumen general de tu sesión y del sistema de control de acceso.
        </p>
      </div>

      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold uppercase text-slate-500">Total de usuarios</span>
            <Users className="h-5 w-5 text-[#0B2545]" />
          </div>
          <p className="mt-3 text-3xl font-bold text-[#0B2545]">{totalUsers ?? "—"}</p>
          <p className="mt-1 text-xs text-slate-400">
            {user?.role.name === "ADMIN" ? "Registrados en el sistema" : "Visible para administradores"}
          </p>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold uppercase text-slate-500">Usuarios activos</span>
            <CheckCircle2 className="h-5 w-5 text-emerald-600" />
          </div>
          <p className="mt-3 text-3xl font-bold text-emerald-600">{activeUsers ?? "—"}</p>
          <p className="mt-1 text-xs text-slate-400">Cuentas habilitadas</p>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold uppercase text-slate-500">Menús disponibles</span>
            <Layers className="h-5 w-5 text-[#133C73]" />
          </div>
          <p className="mt-3 text-3xl font-bold text-[#133C73]">{totalMenus}</p>
          <p className="mt-1 text-xs text-slate-400">Catálogo registrado</p>
        </div>

        <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold uppercase text-slate-500">Tus menús asignados</span>
            <ShieldCheck className="h-5 w-5 text-[#C8102E]" />
          </div>
          <p className="mt-3 text-3xl font-bold text-[#C8102E]">{menus.length}</p>
          <p className="mt-1 text-xs text-slate-400">Permisos activos en tu sesión</p>
        </div>
      </div>

      <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
        <h3 className="text-base font-semibold text-[#0B2545]">Información del usuario autenticado</h3>
        <div className="mt-4 grid gap-4 text-sm sm:grid-cols-3">
          <div>
            <p className="text-xs text-slate-400">Usuario</p>
            <p className="font-medium text-slate-800">{user?.username}</p>
          </div>
          <div>
            <p className="text-xs text-slate-400">Correo electrónico</p>
            <p className="font-medium text-slate-800">{user?.email}</p>
          </div>
          <div>
            <p className="text-xs text-slate-400">Rol asignado</p>
            <span className="inline-block rounded-full bg-[#0B2545]/10 px-2.5 py-0.5 text-xs font-semibold text-[#0B2545]">
              {user?.role.name}
            </span>
          </div>
        </div>
      </div>
    </div>
  );
};
