import React from "react";
import { Link } from "react-router-dom";
import { ShieldAlert } from "lucide-react";

export const UnauthorizedPage: React.FC = () => {
  return (
    <div className="flex min-h-[70vh] flex-col items-center justify-center px-4 text-center">
      <div className="mb-4 flex h-16 w-16 items-center justify-center rounded-full bg-[#C8102E]/10 text-[#C8102E]">
        <ShieldAlert className="h-8 w-8" />
      </div>
      <h1 className="text-2xl font-bold text-[#0B2545]">Acceso denegado</h1>
      <p className="mt-2 max-w-md text-sm text-slate-500">
        No tienes autorización para acceder a esta funcionalidad. Si necesitas permisos adicionales,
        contacta al administrador del sistema.
      </p>
      <Link
        to="/dashboard"
        className="mt-6 rounded-lg bg-[#0B2545] px-5 py-2.5 text-sm font-semibold text-white transition hover:bg-[#133C73]"
      >
        Volver al Dashboard
      </Link>
    </div>
  );
};
