import { apiClient } from "../api/client";
import type { AuditLog, LoginResponse, Menu, User } from "../types";

export const authService = {
  async login(identifier: string, password: string): Promise<LoginResponse> {
    const { data } = await apiClient.post<LoginResponse>("/api/auth/login", { identifier, password });
    return data;
  },
  async me(): Promise<{ user: User; menus: Menu[] }> {
    const { data } = await apiClient.get<{ user: User; menus: Menu[] }>("/api/auth/me");
    return data;
  },
};

export const userService = {
  async list(): Promise<User[]> {
    const { data } = await apiClient.get<User[]>("/api/users");
    return data;
  },
  async create(payload: {
    full_name: string;
    username: string;
    email: string;
    password: string;
    role_name: "ADMIN" | "USER";
    is_active: boolean;
  }): Promise<User> {
    const { data } = await apiClient.post<User>("/api/users", payload);
    return data;
  },
  async update(
    id: number,
    payload: {
      full_name?: string;
      username?: string;
      email?: string;
      password?: string;
      role_name?: "ADMIN" | "USER";
    }
  ): Promise<User> {
    const { data } = await apiClient.put<User>(`/api/users/${id}`, payload);
    return data;
  },
  async setStatus(id: number, is_active: boolean): Promise<User> {
    const { data } = await apiClient.patch<User>(`/api/users/${id}/status`, { is_active });
    return data;
  },
  async getUserMenus(id: number): Promise<Menu[]> {
    const { data } = await apiClient.get<Menu[]>(`/api/users/${id}/menus`);
    return data;
  },
  async assignUserMenus(id: number, menu_ids: number[]): Promise<Menu[]> {
    const { data } = await apiClient.put<Menu[]>(`/api/users/${id}/menus`, { menu_ids });
    return data;
  },
};

export const menuService = {
  async list(): Promise<Menu[]> {
    const { data } = await apiClient.get<Menu[]>("/api/menus");
    return data;
  },
  async create(payload: {
    name: string;
    description?: string;
    route: string;
    icon: string;
    is_active: boolean;
  }): Promise<Menu> {
    const { data } = await apiClient.post<Menu>("/api/menus", payload);
    return data;
  },
};

export const auditService = {
  async list(): Promise<AuditLog[]> {
    const { data } = await apiClient.get<AuditLog[]>("/api/audit");
    return data;
  },
};
