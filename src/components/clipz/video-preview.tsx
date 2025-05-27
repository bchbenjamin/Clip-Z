"use client";
import Image from "next/image";
import { Card, CardContent } from "@/components/ui/card";
import { PlayCircle, PauseCircle, Volume2, Expand, Settings2, Rewind, FastForward } from "lucide-react";
import { Button } from "@/components/ui/button";
import { Slider } from "@/components/ui/slider";
import { useState, useEffect } from 'react';

export function VideoPreview() {
  const [isPlaying, setIsPlaying] = useState(false);
  const [currentTime, setCurrentTime] = useState(0);
  const [duration, setDuration] = useState(60); // Example duration in seconds
  const [isClient, setIsClient] = useState(false);

  useEffect(() => {
    setIsClient(true);
    // Simulate video loading
    setDuration(Math.floor(Math.random() * 120) + 60); // Random duration
  }, []);

  const formatTime = (timeInSeconds: number) => {
    const minutes = Math.floor(timeInSeconds / 60);
    const seconds = Math.floor(timeInSeconds % 60).toString().padStart(2, '0');
    return `${minutes}:${seconds}`;
  };
  
  if (!isClient) {
    return (
      <Card className="w-full shadow-lg overflow-hidden">
        <CardContent className="p-0 aspect-video bg-muted flex items-center justify-center relative">
          <div className="text-muted-foreground">Loading Preview...</div>
        </CardContent>
      </Card>
    );
  }

  return (
    <Card className="w-full shadow-lg overflow-hidden rounded-xl">
      <CardContent className="p-0 aspect-video bg-muted flex items-center justify-center relative group">
        <Image
          src="https://placehold.co/1280x720.png"
          alt="Video preview"
          width={1280}
          height={720}
          className="object-contain w-full h-full"
          priority
          data-ai-hint="video editor"
        />
        {/* Overlay Controls */}
        <div className="absolute inset-0 bg-black/20 opacity-0 group-hover:opacity-100 transition-opacity flex items-center justify-center">
            <Button variant="ghost" size="icon" className="text-white hover:text-accent w-20 h-20" onClick={() => setIsPlaying(!isPlaying)}>
                {isPlaying ? <PauseCircle className="w-16 h-16" /> : <PlayCircle className="w-16 h-16" />}
            </Button>
        </div>

        <div className="absolute bottom-0 left-0 right-0 p-3 md:p-4 bg-gradient-to-t from-black/70 to-transparent transition-all opacity-100 group-hover:opacity-100">
          <div className="w-full mb-2">
            <Slider 
              defaultValue={[0]} 
              value={[currentTime]}
              max={duration} 
              step={1} 
              className="w-full [&>span]:bg-accent [&_.bg-primary]:bg-accent" 
              onValueChange={(value) => setCurrentTime(value[0])}
            />
          </div>
          <div className="flex items-center justify-between gap-2">
            <div className="flex items-center gap-2">
              <Button variant="ghost" size="icon" className="text-white hover:text-accent">
                <Rewind className="h-5 w-5" />
              </Button>
              <Button variant="ghost" size="icon" className="text-white hover:text-accent" onClick={() => setIsPlaying(!isPlaying)}>
                {isPlaying ? <PauseCircle className="h-6 w-6" /> : <PlayCircle className="h-6 w-6" />}
              </Button>
              <Button variant="ghost" size="icon" className="text-white hover:text-accent">
                <FastForward className="h-5 w-5" />
              </Button>
            </div>
            <span className="text-white text-xs font-mono tabular-nums">
              {formatTime(currentTime)} / {formatTime(duration)}
            </span>
            <div className="flex items-center gap-2">
              <Button variant="ghost" size="icon" className="text-white hover:text-accent">
                <Volume2 className="h-5 w-5" />
              </Button>
              <Button variant="ghost" size="icon" className="text-white hover:text-accent">
                <Settings2 className="h-5 w-5" />
              </Button>
              <Button variant="ghost" size="icon" className="text-white hover:text-accent">
                <Expand className="h-5 w-5" />
              </Button>
            </div>
          </div>
        </div>
      </CardContent>
    </Card>
  );
}
