import React, { useEffect, useState } from "react";
import { useSearchParams } from "react-router-dom";
import { Check, Save, ShieldCheck } from "lucide-react";
import { useAuth } from "../../contexts/AuthContext";
import { menuService, userService } from "../../services/api";
import type { Menu, User } from "../../types";

export const MenusPage: React.FC = () => {
  const { user: currentUser, refreshMe } = useAuth();
  const [searchParams] = useSearchParams();
  const [users, setUsers] = useState<User[]>([]);
  const [menus, setMenus] = useState<Menu[]>([]);
  const [selectedUserId, setSelectedUserId] = useState<number | "">("");
  const [assignedIds, setAssignedIds] = useState<number[]>([]);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [message, setMessage] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const loadInitial = async () => {
      setLoading(true);
      try {
        const [usersData, menusData] = await Promise.all([userService.list(), menuService.list()]);
        setUsers(usersData);
        setMenus(menusData);

        const paramId = Number(searchParams.get("userId"));
        if (paramId && usersData.some((u) => u.id === paramId)) {
          setSelectedUserId(paramId);
        } else if (usersData.length > 0) {
          setSelectedUserId(usersData[0].id);
        }
      } catch {
        setError("Error al cargar usuarios y catálogo de menús.");
      } finally {
        setLoading(false);
      }
    };
    void loadInitial();
  }, [searchParams]);

  useEffect(() => {
    const loadAssigned = async () => {
      if (!selectedUserId) return;
      try {
        const userMenus = await userService.getUserMenus(Number(selectedUserId));
        setAssignedIds(userMenus.map((m) => m.id));
      } catch {
        setAssignedIds([]);
      }
    };
    void loadAssigned();
  }, [selectedUserId]);

  const toggleMenu = (menuId: number) => {
    setAssignedIds((prev) =>
      prev.includes(menuId) ? prev.filter((id) => id !== menuId) : [...prev, menuId]
    );
  };

  const handleSave = async () => {
    if (!selectedUserId) return;
    setSaving(true);
    setMessage(null);
    setError(null);
    try {
      await userService.assignUserMenus(Number(selectedUserId), assignedIds);
      setMessage("Permisos de menús actualizados correctamente.");
      if (currentUser?.id === Number(selectedUserId)) {
        await refreshMe();
      }
    } catch {
      setError("No se pudieron guardar los cambios.");
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center gap-3">
        <ShieldCheck className="h-6 w-6 text-[#0B2545]" />
        <div>
          <h2 className="text-2xl font-bold text-[#0B2545]">Administración de menús</h2>
          <p className="text-sm text-slate-500">
            Selecciona un usuario y marca los menús a los que tendrá acceso dinámico.
          </p>
        </div>
      </div>

      {message && (
        <div className="rounded-lg border border-emerald-200 bg-emerald-50 px-4 py-3 text-sm text-emerald-700">
          {message}
        </div>
      )}
      {error && (
        <div className="rounded-lg border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-700">
          {error}
        </div>
      )}

      <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
        {loading ? (
          <p className="text-sm text-slate-500">Cargando configuración...</p>
        ) : (
          <div className="space-y-6">
            <div className="max-w-md">
              <label className="mb-1.5 block text-sm font-medium text-slate-700">
                Seleccionar usuario
              </label>
              <select
                value={selectedUserId}
                onChange={(e) => setSelectedUserId(Number(e.target.value))}
                className="w-full rounded-lg border border-slate-300 px-3 py-2.5 text-sm focus:border-[#0B2545] focus:outline-none"
              >
                {users.map((u) => (
                  <option key={u.id} value={u.id}>
                    {u.full_name} (@{u.username}) — {u.role.name}
                  </option>
                ))}
              </select>
            </div>

            <div>
              <p className="mb-3 text-sm font-medium text-slate-700">Menús disponibles</p>
              <div className="grid gap-3 sm:grid-cols-2">
                {menus.map((menu) => {
                  const checked = assignedIds.includes(menu.id);
                  return (
                    <button
                      key={menu.id}
                      type="button"
                      onClick={() => toggleMenu(menu.id)}
                      className={`flex items-start justify-between rounded-xl border p-4 text-left transition ${
                        checked
                          ? "border-[#0B2545] bg-[#0B2545]/5"
                          : "border-slate-200 hover:border-slate-300"
                      }`}
                    >
                      <div>
                        <p className="text-sm font-semibold text-[#0B2545]">{menu.name}</p>
                        <p className="mt-0.5 text-xs text-slate-500">{menu.description}</p>
                        <p className="mt-1 text-[11px] font-mono text-slate-400">{menu.route}</p>
                      </div>
                      <span
                        className={`flex h-5 w-5 shrink-0 items-center justify-center rounded border ${
                          checked
                            ? "border-[#0B2545] bg-[#0B2545] text-white"
                            : "border-slate-300 bg-white"
                        }`}
                      >
                        {checked && <Check className="h-3.5 w-3.5" />}
                      </span>
                    </button>
                  );
                })}
              </div>
            </div>

            <div className="flex justify-end">
              <button
                onClick={handleSave}
                disabled={saving || !selectedUserId}
                className="inline-flex items-center gap-2 rounded-lg bg-[#C8102E] px-5 py-2.5 text-sm font-semibold text-white transition hover:bg-[#a50d26] disabled:opacity-60"
              >
                <Save className="h-4 w-4" />
                {saving ? "Guardando..." : "Guardar cambios"}
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};
