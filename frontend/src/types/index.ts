export interface Role {
  id: number;
  name: "ADMIN" | "USER";
  description?: string | null;
}

export interface User {
  id: number;
  full_name: string;
  username: string;
  email: string;
  is_active: boolean;
  role: Role;
  created_at: string;
  updated_at: string;
}

export interface Menu {
  id: number;
  name: string;
  description?: string | null;
  route: string;
  icon: string;
  is_active: boolean;
  created_at: string;
}

export interface AuditLog {
  id: number;
  user_id?: number | null;
  action: string;
  entity: string;
  entity_id?: number | null;
  description: string;
  ip_address?: string | null;
  created_at: string;
}

export interface LoginResponse {
  access_token: string;
  token_type: string;
  user: User;
  menus: Menu[];
}
