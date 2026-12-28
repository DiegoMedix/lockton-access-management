import React, { createContext, useContext, useEffect, useState } from "react";
import { authService } from "../services/api";
import type { Menu, User } from "../types";

interface AuthContextValue {
  user: User | null;
  menus: Menu[];
  loading: boolean;
  login: (identifier: string, password: string) => Promise<void>;
  logout: () => void;
  refreshMe: () => Promise<void>;
  hasRouteAccess: (route: string) => boolean;
}

const AuthContext = createContext<AuthContextValue | undefined>(undefined);

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null);
  const [menus, setMenus] = useState<Menu[]>([]);
  const [loading, setLoading] = useState(true);

  const refreshMe = async () => {
    const token = localStorage.getItem("lockton_token");
    if (!token) {
      setUser(null);
      setMenus([]);
      setLoading(false);
      return;
    }
    try {
      const data = await authService.me();
      setUser(data.user);
      setMenus(data.menus);
    } catch {
      localStorage.removeItem("lockton_token");
      setUser(null);
      setMenus([]);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    void refreshMe();
  }, []);

  const login = async (identifier: string, password: string) => {
    const res = await authService.login(identifier, password);
    localStorage.setItem("lockton_token", res.access_token);
    setUser(res.user);
    setMenus(res.menus);
  };

  const logout = () => {
    localStorage.removeItem("lockton_token");
    setUser(null);
    setMenus([]);
  };

  const hasRouteAccess = (route: string) => {
    return menus.some((m) => m.route === route && m.is_active);
  };

  return (
    <AuthContext.Provider value={{ user, menus, loading, login, logout, refreshMe, hasRouteAccess }}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = (): AuthContextValue => {
  const ctx = useContext(AuthContext);
  if (!ctx) {
    throw new Error("useAuth debe usarse dentro de AuthProvider");
  }
  return ctx;
};
