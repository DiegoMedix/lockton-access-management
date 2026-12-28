import React, { useEffect, useState } from "react";
import { FileBarChart } from "lucide-react";
import { useAuth } from "../../contexts/AuthContext";
import { auditService } from "../../services/api";
import type { AuditLog } from "../../types";

export const ReportsPage: React.FC = () => {
  const { user } = useAuth();
  const [logs, setLogs] = useState<AuditLog[]>([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    const loadAudit = async () => {
      if (user?.role.name !== "ADMIN") return;
      setLoading(true);
      try {
        const data = await auditService.list();
        setLogs(data);
      } catch {
        setLogs([]);
      } finally {
        setLoading(false);
      }
    };
    void loadAudit();
  }, [user]);

  return (
    <div className="space-y-6">
      <div className="flex items-center gap-3">
        <FileBarChart className="h-6 w-6 text-[#0B2545]" />
        <div>
          <h2 className="text-2xl font-bold text-[#0B2545]">Reportes y Auditoría</h2>
          <p className="text-sm text-slate-500">
            Consulta de actividad del sistema y trazabilidad de seguridad.
          </p>
        </div>
      </div>

      {user?.role.name === "ADMIN" ? (
        <div className="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
          <div className="border-b border-slate-200 px-6 py-4">
            <h3 className="text-sm font-semibold text-[#0B2545]">Últimos registros de auditoría</h3>
          </div>
          {loading ? (
            <div className="p-6 text-sm text-slate-500">Cargando registros...</div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-left text-sm">
                <thead className="bg-slate-50 text-xs uppercase text-slate-500">
                  <tr>
                    <th className="px-6 py-3">Fecha</th>
                    <th className="px-6 py-3">Acción</th>
                    <th className="px-6 py-3">Entidad</th>
                    <th className="px-6 py-3">Descripción</th>
                    <th className="px-6 py-3">IP</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-200">
                  {logs.map((log) => (
                    <tr key={log.id} className="hover:bg-slate-50">
                      <td className="whitespace-nowrap px-6 py-3 text-xs text-slate-500">
                        {new Date(log.created_at).toLocaleString()}
                      </td>
                      <td className="px-6 py-3 font-semibold text-[#0B2545]">{log.action}</td>
                      <td className="px-6 py-3 text-slate-600">{log.entity}</td>
                      <td className="px-6 py-3 text-slate-700">{log.description}</td>
                      <td className="px-6 py-3 text-xs text-slate-400">{log.ip_address || "—"}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      ) : (
        <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
          <p className="text-sm text-slate-700">
            Tienes acceso al módulo de <strong>Reportes</strong>. Los registros detallados de auditoría
            están reservados para usuarios con rol <strong>ADMIN</strong>.
          </p>
        </div>
      )}
    </div>
  );
};
