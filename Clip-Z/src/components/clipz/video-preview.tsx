
"use client";
import Image from "next/image";
import { Card, CardContent } from "@/components/ui/card";
import { PlayCircle, PauseCircle, Volume2, Expand, Settings2, Rewind, FastForward, Info } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Slider } from "@/components/ui/slider";
import { useState, useEffect } from 'react';
import { Clip } from "@/app/page";
import { Badge } from "@/components/ui/badge";

interface VideoPreviewProps {
  selectedClip?: Clip;
}

export function VideoPreview({ selectedClip }: VideoPreviewProps) {
  const [isPlaying, setIsPlaying] = useState(false);
  const [currentTime, setCurrentTime] = useState(0);
  const [duration, setDuration] = useState(15);
  const [isClient, setIsClient] = useState(false);

  useEffect(() => {
    setIsClient(true);
  }, []);

  const formatTime = (timeInSeconds: number) => {
    const minutes = Math.floor(timeInSeconds / 60);
    const seconds = Math.floor(timeInSeconds % 60).toString().padStart(2, '0');
    return `${minutes}:${seconds}`;
  };
  
  if (!isClient) return null;

  return (
    <Card className="w-full shadow-lg overflow-hidden rounded-xl border-2">
      <CardContent className="p-0 aspect-video bg-black flex items-center justify-center relative group">
        {selectedClip ? (
            <Image
                src={selectedClip.thumbnailUrl}
                alt={selectedClip.name}
                width={1280}
                height={720}
                className="object-contain w-full h-full opacity-90 transition-opacity group-hover:opacity-100"
                priority
                data-ai-hint="video frame"
            />
        ) : (
            <div className="flex flex-col items-center gap-4 text-muted-foreground">
                <PlayCircle className="w-16 h-16 opacity-20" />
                <p className="text-sm font-medium">Select a clip to preview</p>
            </div>
        )}

        {/* Status Badges */}
        <div className="absolute top-4 left-4 flex flex-wrap gap-2 pointer-events-none">
            {selectedClip?.crop && <Badge variant="secondary" className="bg-black/50 text-white backdrop-blur-sm">Crop: {selectedClip.crop}</Badge>}
            {selectedClip?.bgRemoved && <Badge variant="secondary" className="bg-primary/50 text-white backdrop-blur-sm">AI BG Removed</Badge>}
            {selectedClip?.upscale && <Badge variant="secondary" className="bg-accent/50 text-accent-foreground backdrop-blur-sm">Upscale: {selectedClip.upscale}</Badge>}
        </div>

        {/* Overlay Controls */}
        {selectedClip && (
            <div className="absolute inset-0 bg-black/20 opacity-0 group-hover:opacity-100 transition-opacity flex items-center justify-center">
                <Button variant="ghost" size="icon" className="text-white hover:text-accent w-20 h-20" onClick={() => setIsPlaying(!isPlaying)}>
                    {isPlaying ? <PauseCircle className="w-16 h-16" /> : <PlayCircle className="w-16 h-16" />}
                </Button>
            </div>
        )}

        <div className="absolute bottom-0 left-0 right-0 p-3 md:p-4 bg-gradient-to-t from-black/80 via-black/40 to-transparent">
          <div className="w-full mb-2">
            <Slider 
              defaultValue={[0]} 
              value={[currentTime]}
              max={duration} 
              step={0.1} 
              className="w-full [&>span]:bg-accent [&_.bg-primary]:bg-accent" 
              onValueChange={(value) => setCurrentTime(value[0])}
            />
          </div>
          <div className="flex items-center justify-between gap-2">
            <div className="flex items-center gap-1 md:gap-2">
              <Button variant="ghost" size="icon" className="text-white hover:text-accent h-8 w-8">
                <Rewind className="h-4 w-4" />
              </Button>
              <Button variant="ghost" size="icon" className="text-white hover:text-accent h-8 w-8" onClick={() => setIsPlaying(!isPlaying)}>
                {isPlaying ? <PauseCircle className="h-5 w-5" /> : <PlayCircle className="h-5 w-5" />}
              </Button>
              <Button variant="ghost" size="icon" className="text-white hover:text-accent h-8 w-8">
                <FastForward className="h-4 w-4" />
              </Button>
            </div>
            
            <div className="flex-1 text-center">
                <span className="text-white text-[10px] md:text-xs font-mono tabular-nums bg-black/50 px-2 py-1 rounded">
                    {formatTime(currentTime)} / {formatTime(duration)}
                </span>
            </div>

            <div className="flex items-center gap-1 md:gap-2">
              <Button variant="ghost" size="icon" className="text-white hover:text-accent h-8 w-8">
                <Volume2 className="h-4 w-4" />
              </Button>
              <Button variant="ghost" size="icon" className="text-white hover:text-accent h-8 w-8">
                <Settings2 className="h-4 w-4" />
              </Button>
              <Button variant="ghost" size="icon" className="text-white hover:text-accent h-8 w-8">
                <Expand className="h-4 w-4" />
              </Button>
            </div>
          </div>
        </div>
      </CardContent>
    </Card>
  );
}
