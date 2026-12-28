import React from "react";
import { FileBarChart, LayoutDashboard, Menu as MenuIcon, ShieldCheck, Users } from "lucide-react";

const iconRegistry: Record<string, React.ComponentType<{ className?: string }>> = {
  LayoutDashboard,
  Users,
  ShieldCheck,
  FileBarChart,
};

export const DynamicIcon: React.FC<{ name: string; className?: string }> = ({ name, className }) => {
  const IconComponent = iconRegistry[name] || MenuIcon;
  return <IconComponent className={className} />;
};
