"use client";
import {
  SidebarProvider,
  Sidebar,
  SidebarContent,
  SidebarInset,
} from "@/components/ui/sidebar";
import React from 'react';

interface AppShellProps {
  toolbar: React.ReactNode;
  header: React.ReactNode;
  mainContent: React.ReactNode;
  timeline: React.ReactNode;
}

export function AppShell({ toolbar, header, mainContent, timeline }: AppShellProps) {
  return (
    <SidebarProvider defaultOpen={true} >
      <div className="flex min-h-screen bg-background">
        <Sidebar 
          collapsible="icon" 
          side="left" 
          variant="sidebar" 
          className="border-r border-sidebar-border"
        >
          <SidebarContent className="p-2 pt-16 md:pt-2"> {/* pt-16 for mobile header space, md:pt-2 for desktop */}
            {toolbar}
          </SidebarContent>
        </Sidebar>
        <SidebarInset className="flex flex-col flex-1 overflow-hidden">
          {header}
          <main className="flex-1 flex flex-col p-4 md:p-6 gap-4 md:gap-6 overflow-y-auto">
            {mainContent}
          </main>
          <div className="border-t border-border bg-background"> {/* Timeline container */}
            {timeline}
          </div>
        </SidebarInset>
      </div>
    </SidebarProvider>
  );
}
