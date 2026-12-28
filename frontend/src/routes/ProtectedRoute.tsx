import React from "react";
import { Navigate } from "react-router-dom";
import { useAuth } from "../contexts/AuthContext";

interface ProtectedRouteProps {
  children: React.ReactNode;
  requiredRoute?: string;
}

export const ProtectedRoute: React.FC<ProtectedRouteProps> = ({ children, requiredRoute }) => {
  const { user, loading, hasRouteAccess } = useAuth();

  if (loading) {
    return (
      <div className="flex h-screen items-center justify-center bg-[#F4F6F9]">
        <div className="h-10 w-10 animate-spin rounded-full border-4 border-[#0B2545] border-t-transparent" />
      </div>
    );
  }

  if (!user) {
    return <Navigate to="/login" replace />;
  }

  if (requiredRoute && !hasRouteAccess(requiredRoute)) {
    return <Navigate to="/unauthorized" replace />;
  }

  return <>{children}</>;
};
