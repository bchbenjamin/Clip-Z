import { SidebarTrigger } from "@/components/ui/sidebar";
import Link from "next/link";
import { ClipzLogo } from "@/components/icons/clipz-logo";
import { Button } from "@/components/ui/button";
import { UserCircle } from "lucide-react";

export function AppHeader() {
  return (
    <header className="sticky top-0 z-30 flex h-16 items-center gap-4 border-b bg-background/80 backdrop-blur-sm px-4 md:px-6 shadow-sm">
      <div className="flex items-center gap-2">
        {/* SidebarTrigger is visible on mobile to open the sidebar */}
        {/* The sidebar itself has an internal mechanism to collapse/expand on desktop */}
        <SidebarTrigger className="md:hidden" /> 
        <Link href="/" className="flex items-center gap-2 text-lg font-semibold md:text-base">
          <ClipzLogo className="h-7 w-7 text-primary" />
          <span className="font-bold hidden md:inline-block">ClipZ</span>
        </Link>
      </div>
      <div className="flex-1" /> {/* Spacer */}
      <Button variant="ghost" size="icon">
        <UserCircle className="h-6 w-6" />
        <span className="sr-only">User Profile</span>
      </Button>
    </header>
  );
}
