
import Image from "next/image";
import { GripVertical, PlusCircle, CheckCircle2 } from "lucide-react";
import { cn } from "@/lib/utils";

interface ClipCardProps {
  thumbnailUrl: string;
  duration: string;
  name: string;
  isSelected?: boolean;
  onClick?: () => void;
}

export function ClipCard({ thumbnailUrl, duration, name, isSelected, onClick }: ClipCardProps) {
  return (
    <div 
      onClick={onClick}
      className={cn(
        "group relative flex-shrink-0 w-40 h-[110px] rounded-lg overflow-hidden shadow-md bg-card border transition-all cursor-pointer hover:shadow-xl",
        isSelected ? "border-primary ring-2 ring-primary ring-offset-2" : "border-border hover:border-primary/50"
      )}
    >
      <Image
        src={thumbnailUrl}
        alt={`Thumbnail for ${name}`}
        width={160}
        height={90}
        className="w-full h-[90px] object-cover"
        data-ai-hint="video still"
      />
      <div className="absolute top-1 left-1 bg-black/50 text-white text-[10px] px-1.5 py-0.5 rounded backdrop-blur-sm">
        {duration}
      </div>
      {isSelected && (
        <div className="absolute top-1 right-1 text-primary">
          <CheckCircle2 className="w-4 h-4 fill-white" />
        </div>
      )}
      <div className="absolute bottom-0 left-0 right-0 h-[20px] bg-background/90 px-2 flex items-center justify-start border-t">
        <span className="text-[10px] text-foreground font-medium truncate">{name}</span>
      </div>
      {/* Drag handles (visual only) */}
      <div className="absolute top-1/2 -translate-y-1/2 left-0.5 text-white/70 opacity-0 group-hover:opacity-100 transition-opacity p-1">
          <GripVertical className="w-3 h-3" />
      </div>
       <div className="absolute top-1/2 -translate-y-1/2 right-0.5 text-white/70 opacity-0 group-hover:opacity-100 transition-opacity p-1">
          <GripVertical className="w-3 h-3" />
      </div>
    </div>
  );
}

export function AddClipCard({ onClick }: { onClick: () => void }) {
  return (
    <div 
      onClick={onClick}
      className="flex-shrink-0 w-40 h-[110px] border-2 border-dashed border-border rounded-lg flex flex-col items-center justify-center text-muted-foreground hover:border-primary hover:text-primary cursor-pointer transition-all duration-150 ease-in-out hover:shadow-md bg-muted/10"
    >
        <PlusCircle className="w-6 h-6 mb-1" />
        <span className="text-xs font-medium">Add Clip</span>
    </div>
  )
}
