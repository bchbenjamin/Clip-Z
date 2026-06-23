
"use client";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { ScrollArea, ScrollBar } from "@/components/ui/scroll-area";
import { ClipCard, AddClipCard } from "./clip-card";
import { Clip } from "@/app/page";

interface TimelineProps {
  clips: Clip[];
  selectedClipId: string | null;
  onSelectClip: (id: string) => void;
  onAddClip: () => void;
}

export function Timeline({ clips, selectedClipId, onSelectClip, onAddClip }: TimelineProps) {
  return (
    <Card className="shadow-none border-t border-b-0 border-l-0 border-r-0 rounded-none bg-background">
      <CardHeader className="py-2 px-4 md:px-6">
        <div className="flex items-center justify-between">
            <div>
                <CardTitle className="text-sm font-semibold">Sequence Timeline</CardTitle>
                <CardDescription className="text-[10px]">Arrange and edit individual clips in your project.</CardDescription>
            </div>
            <div className="text-[10px] font-mono text-muted-foreground">
                Total Length: {clips.length * 15}s
            </div>
        </div>
      </CardHeader>
      <CardContent className="p-2 md:p-3">
        <ScrollArea className="w-full whitespace-nowrap rounded-md">
          <div className="flex w-max space-x-3 p-1 pb-4">
            {clips.map((clip) => (
              <ClipCard 
                key={clip.id} 
                thumbnailUrl={clip.thumbnailUrl} 
                duration={clip.duration} 
                name={clip.name}
                isSelected={selectedClipId === clip.id}
                onClick={() => onSelectClip(clip.id)}
              />
            ))}
            <AddClipCard onClick={onAddClip} />
          </div>
          <ScrollBar orientation="horizontal" />
        </ScrollArea>
      </CardContent>
    </Card>
  );
}
