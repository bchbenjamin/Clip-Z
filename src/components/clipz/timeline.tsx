"use client";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { ScrollArea, ScrollBar } from "@/components/ui/scroll-area";
import { ClipCard, AddClipCard } from "./clip-card";
import React, { useEffect, useState } from 'react';

interface Clip {
  id: string;
  thumbnailUrl: string;
  duration: string;
  name: string;
}

export function Timeline() {
  const [sampleClips, setSampleClips] = useState<Clip[]>([]);

  useEffect(() => {
    // Ensure this runs only on the client
    const generateRandomClips = () => {
      const numClips = Math.floor(Math.random() * 3) + 3; // 3 to 5 clips
      return Array.from({ length: numClips }, (_, i) => ({
        id: `${i + 1}-${Math.random().toString(36).substring(7)}`,
        thumbnailUrl: `https://placehold.co/160x90.png?id=${Math.random()}`,
        duration: `0:${Math.floor(Math.random() * 50 + 10).toString().padStart(2, '0')}`, // Random duration between 10-59s
        name: `Clip ${i + 1}`,
      }));
    };
    setSampleClips(generateRandomClips());
  }, []);


  return (
    <Card className="shadow-none border-none rounded-none"> {/* Remove card shell if it's part of a larger layout piece */}
      <CardHeader className="py-3 px-4 md:px-6">
        <CardTitle className="text-base md:text-lg">Timeline</CardTitle>
        <CardDescription className="text-xs md:text-sm">Arrange your video clips. Drag and drop to reorder.</CardDescription>
      </CardHeader>
      <CardContent className="p-3 md:p-4">
        <ScrollArea className="w-full whitespace-nowrap rounded-md pb-2.5"> {/* Added padding-bottom for scrollbar */}
          <div className="flex w-max space-x-3 p-1">
            {sampleClips.map((clip) => (
              <ClipCard key={clip.id} thumbnailUrl={clip.thumbnailUrl} duration={clip.duration} name={clip.name} />
            ))}
            <AddClipCard />
          </div>
          <ScrollBar orientation="horizontal" />
        </ScrollArea>
      </CardContent>
    </Card>
  );
}
