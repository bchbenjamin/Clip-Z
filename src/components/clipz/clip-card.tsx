import Image from "next/image";
import { GripVertical, PlusCircle } from "lucide-react";

interface ClipCardProps {
  thumbnailUrl: string;
  duration: string;
  name: string;
}

export function ClipCard({ thumbnailUrl, duration, name }: ClipCardProps) {
  return (
    <div className="group relative flex-shrink-0 w-40 h-[110px] rounded-lg overflow-hidden shadow-md bg-card border border-border cursor-grab active:cursor-grabbing transition-all hover:shadow-xl hover:border-primary">
      <Image
        src={thumbnailUrl}
        alt={`Thumbnail for ${name}`}
        width={160}
        height={90}
        className="w-full h-[90px] object-cover"
        data-ai-hint="video still"
      />
      <div className="absolute top-1 left-1 bg-black/50 text-white text-xs px-1.5 py-0.5 rounded">
        {duration}
      </div>
      <div className="absolute bottom-0 left-0 right-0 h-[20px] bg-gradient-to-t from-black/80 to-transparent px-2 flex items-center justify-start">
        <span className="text-xs text-white font-medium truncate">{name}</span>
      </div>
      {/* Drag handles (visual only) */}
      <div className="absolute top-1/2 -translate-y-1/2 left-0.5 text-white/50 opacity-0 group-hover:opacity-100 transition-opacity p-1">
          <GripVertical className="w-4 h-4" />
      </div>
       <div className="absolute top-1/2 -translate-y-1/2 right-0.5 text-white/50 opacity-0 group-hover:opacity-100 transition-opacity p-1">
          <GripVertical className="w-4 h-4" />
      </div>
    </div>
  );
}

export function AddClipCard() {
  return (
    <div className="flex-shrink-0 w-40 h-[110px] border-2 border-dashed border-border rounded-lg flex flex-col items-center justify-center text-muted-foreground hover:border-primary hover:text-primary cursor-pointer transition-all duration-150 ease-in-out hover:shadow-md">
        <PlusCircle className="w-8 h-8 mb-1" />
        <span className="text-sm font-medium">Add Clip</span>
    </div>
  )
}
