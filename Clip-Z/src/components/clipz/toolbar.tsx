"use client";
import { SidebarMenu, SidebarMenuItem, SidebarMenuButton } from "@/components/ui/sidebar";
import { UploadCloud, Crop, Wand2, Scaling, Music2, Layers } from "lucide-react";

// Define ToolId type for clarity, ensure it's available in page.tsx as well
type ToolId = "crop" | "bg-remove" | "upscale" | "audio" | "transitions" | null;

const tools = [
  { id: "upload", label: "Upload & Merge", icon: UploadCloud, toolId: null as ToolId },
  { id: "crop", label: "Crop Video", icon: Crop, toolId: "crop" as ToolId },
  { id: "bg-remove", label: "Remove Background", icon: Wand2, toolId: "bg-remove" as ToolId },
  { id: "upscale", label: "Upscale Resolution", icon: Scaling, toolId: "upscale" as ToolId },
  { id: "audio", label: "Manage Audio", icon: Music2, toolId: "audio" as ToolId },
  { id: "transitions", label: "Add Transitions", icon: Layers, toolId: "transitions" as ToolId },
];

interface ToolbarProps {
  onToolSelect: (toolId: ToolId) => void;
  activeTool: ToolId;
}

export function Toolbar({ onToolSelect, activeTool }: ToolbarProps) {
  return (
    <SidebarMenu>
      {tools.map((tool) => (
        <SidebarMenuItem key={tool.id}>
          <SidebarMenuButton 
            onClick={() => onToolSelect(tool.toolId)} 
            tooltip={{ children: tool.label, side: "right", align: "center" }}
            className="w-full justify-start"
            isActive={activeTool === tool.toolId && tool.toolId !== null} // Only active if it's a panel-opening tool
          >
            <tool.icon className="h-5 w-5" />
            <span>{tool.label}</span>
          </SidebarMenuButton>
        </SidebarMenuItem>
      ))}
    </SidebarMenu>
  );
}
