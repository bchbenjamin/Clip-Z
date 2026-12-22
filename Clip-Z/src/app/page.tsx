
"use client";
import { AppShell } from "@/components/layout/app-shell";
import { AppHeader } from "@/components/clipz/header";
import { Toolbar } from "@/components/clipz/toolbar";
import { VideoPreview } from "@/components/clipz/video-preview";
import { Timeline } from "@/components/clipz/timeline";
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";
import { Switch } from "@/components/ui/switch";
import { Slider } from "@/components/ui/slider";
import { Sparkles, Check, Wand2, Loader2 } from "lucide-react";
import React, { useState, useEffect } from "react";
import { useToast } from "@/hooks/use-toast";
import { enhanceClip } from "@/ai/flows/video-ai-flow";
import placeholderData from "@/app/lib/placeholder-images.json";

export type ToolId = "crop" | "bg-remove" | "upscale" | "audio" | "transitions" | "upload" | null;

export interface Clip {
  id: string;
  name: string;
  thumbnailUrl: string;
  duration: string;
  crop?: string;
  bgRemoved?: boolean;
  upscale?: string;
  volume?: number;
  transition?: string;
}

export default function ClipZPage() {
  const { toast } = useToast();
  const [activeTool, setActiveTool] = useState<ToolId>(null);
  const [clips, setClips] = useState<Clip[]>([]);
  const [selectedClipId, setSelectedClipId] = useState<string | null>(null);
  const [isEnhancing, setIsEnhancing] = useState(false);

  useEffect(() => {
    // Initial sample clips
    const initialClips = placeholderData.clips.map(p => ({
      id: p.id,
      name: `Clip ${p.id}`,
      thumbnailUrl: p.url,
      duration: "0:15",
      volume: 75
    }));
    setClips(initialClips);
  }, []);

  const selectedClip = clips.find(c => c.id === selectedClipId);

  const handleToolSelect = (toolId: ToolId) => {
    setActiveTool(activeTool === toolId ? null : toolId);
  };

  const handleUpdateClip = (updates: Partial<Clip>) => {
    if (!selectedClipId) return;
    setClips(prev => prev.map(c => c.id === selectedClipId ? { ...c, ...updates } : c));
    toast({
      title: "Clip Updated",
      description: "Changes have been saved to the timeline.",
    });
  };

  const handleAddClip = () => {
    const newId = (clips.length + 1).toString();
    const newClip: Clip = {
      id: newId,
      name: `New Clip ${newId}`,
      thumbnailUrl: `https://picsum.photos/seed/${newId}/600/400`,
      duration: "0:10",
      volume: 80
    };
    setClips([...clips, newClip]);
    setSelectedClipId(newId);
    toast({
      title: "Clip Added",
      description: "A new clip has been added to your project.",
    });
  };

  const handleMagicEnhance = async () => {
    if (!selectedClip) return;
    setIsEnhancing(true);
    try {
      const result = await enhanceClip({
        thumbnailUrl: selectedClip.thumbnailUrl,
        currentName: selectedClip.name
      });
      handleUpdateClip({ name: result.suggestedTitle });
      toast({
        title: "Magic Applied!",
        description: `Suggested Title: ${result.suggestedTitle}`,
      });
    } catch (error) {
      toast({
        variant: "destructive",
        title: "Enhancement Failed",
        description: "The AI was unable to enhance this clip.",
      });
    } finally {
      setIsEnhancing(false);
    }
  };

  const renderToolPanel = () => {
    if (!activeTool) return null;
    if (activeTool === 'upload') {
        return (
            <Card className="shadow-lg h-full flex flex-col">
                <CardHeader>
                    <CardTitle className="text-lg">Project Media</CardTitle>
                    <CardDescription className="text-sm">Manage and add clips to your timeline.</CardDescription>
                </CardHeader>
                <CardContent className="flex-1 space-y-4">
                    <Button variant="outline" className="w-full border-dashed" onClick={handleAddClip}>
                        Upload New Clip
                    </Button>
                    <div className="text-xs text-muted-foreground italic">
                        Tip: Drag clips in the timeline below to reorder your sequence.
                    </div>
                </CardContent>
            </Card>
        );
    }

    if (!selectedClip) {
      return (
        <Card className="shadow-lg h-full flex flex-col items-center justify-center p-6 text-center">
          <p className="text-sm text-muted-foreground">Please select a clip from the timeline to edit its properties.</p>
        </Card>
      );
    }

    let panelContent;
    let panelTitle = "";
    let panelDescription = "";

    switch (activeTool) {
      case "crop":
        panelTitle = "Crop Video";
        panelDescription = "Adjust dimensions or select an aspect ratio.";
        panelContent = (
          <div className="grid gap-4">
            <div>
              <Label htmlFor="aspect-ratio">Aspect Ratio</Label>
              <Select defaultValue={selectedClip.crop || "original"} onValueChange={(v) => handleUpdateClip({ crop: v })}>
                <SelectTrigger id="aspect-ratio"><SelectValue placeholder="Original" /></SelectTrigger>
                <SelectContent>
                  <SelectItem value="original">Original</SelectItem>
                  <SelectItem value="16:9">16:9 (Widescreen)</SelectItem>
                  <SelectItem value="9:16">9:16 (Vertical)</SelectItem>
                  <SelectItem value="1:1">1:1 (Square)</SelectItem>
                </SelectContent>
              </Select>
            </div>
          </div>
        );
        break;
      case "bg-remove":
        panelTitle = "Background Removal";
        panelDescription = "Automatically remove or replace the background.";
        panelContent = (
          <div className="grid gap-4">
            <div className="flex items-center space-x-2">
              <Switch 
                id="enable-bg-remove" 
                checked={!!selectedClip.bgRemoved} 
                onCheckedChange={(v) => handleUpdateClip({ bgRemoved: v })}
              />
              <Label htmlFor="enable-bg-remove">Enable AI Background Removal</Label>
            </div>
          </div>
        );
        break;
      case "upscale":
        panelTitle = "Resolution Upscaling";
        panelDescription = "Enhance video resolution using AI.";
        panelContent = (
           <div className="grid gap-4">
            <Label htmlFor="upscale-factor">Upscale Factor</Label>
            <Select defaultValue={selectedClip.upscale || "1x"} onValueChange={(v) => handleUpdateClip({ upscale: v })}>
              <SelectTrigger id="upscale-factor"><SelectValue /></SelectTrigger>
              <SelectContent>
                <SelectItem value="1x">None</SelectItem>
                <SelectItem value="2x">2x AI Super Res</SelectItem>
                <SelectItem value="4x">4x Ultra HD</SelectItem>
              </SelectContent>
            </Select>
          </div>
        );
        break;
      case "audio":
        panelTitle = "Manage Audio";
        panelDescription = "Adjust clip volume and audio settings.";
        panelContent = (
          <div className="grid gap-4">
              <div>
                <Label htmlFor="master-volume">Clip Volume: <span className="text-primary font-semibold">{selectedClip.volume || 75}%</span></Label>
                <Slider 
                    id="master-volume" 
                    defaultValue={[selectedClip.volume || 75]} 
                    max={100} 
                    step={1} 
                    onValueCommit={(v) => handleUpdateClip({ volume: v[0] })}
                />
              </div>
          </div>
        );
        break;
      case "transitions":
        panelTitle = "Video Transitions";
        panelDescription = "Add transitions before this clip.";
        panelContent = (
          <div className="grid gap-4">
            <Label htmlFor="transition-type">Transition Style</Label>
            <Select defaultValue={selectedClip.transition || "none"} onValueChange={(v) => handleUpdateClip({ transition: v })}>
              <SelectTrigger id="transition-type"><SelectValue /></SelectTrigger>
              <SelectContent>
                <SelectItem value="none">None</SelectItem>
                <SelectItem value="fade">Fade</SelectItem>
                <SelectItem value="slide">Slide</SelectItem>
                <SelectItem value="blur">Blur Dissolve</SelectItem>
              </SelectContent>
            </Select>
          </div>
        );
        break;
    }

    return (
        <Card className="shadow-lg h-full flex flex-col">
            <CardHeader>
                 <div className="flex justify-between items-start">
                    <div>
                        <CardTitle className="text-lg">{panelTitle}</CardTitle>
                        <CardDescription className="text-sm">{panelDescription}</CardDescription>
                    </div>
                    <Button 
                        variant="secondary" 
                        size="sm" 
                        onClick={handleMagicEnhance} 
                        disabled={isEnhancing}
                        className="bg-accent/10 hover:bg-accent/20 text-accent-foreground"
                    >
                        {isEnhancing ? <Loader2 className="h-4 w-4 animate-spin" /> : <Wand2 className="h-4 w-4 mr-2" />}
                        Magic Enhance
                    </Button>
                 </div>
            </CardHeader>
            <CardContent className="flex-1 overflow-y-auto">
              <div className="mb-6 p-3 bg-muted rounded-md border text-sm italic text-muted-foreground">
                Editing: <span className="font-semibold text-foreground">{selectedClip.name}</span>
              </div>
              {panelContent}
            </CardContent>
            <CardFooter className="border-t pt-4">
                <Button className="w-full bg-primary hover:bg-primary/90 text-primary-foreground" onClick={() => handleToolSelect(null)}>
                    <Check className="mr-2 h-4 w-4" /> Finalize Changes
                </Button>
            </CardFooter>
        </Card>
    );
  };

  return (
    <AppShell
      header={<AppHeader />}
      toolbar={<Toolbar onToolSelect={handleToolSelect} activeTool={activeTool} />}
      mainContent={
        <div className="flex-1 grid lg:grid-cols-3 gap-6 items-start">
          <div className="lg:col-span-2">
            <VideoPreview selectedClip={selectedClip} />
          </div>
          <div className="lg:col-span-1 h-full min-h-[300px]">
            {activeTool ? renderToolPanel() : (
                <Card className="h-full flex flex-col items-center justify-center text-center bg-muted/20 border-2 border-dashed border-border/60 shadow-inner rounded-xl">
                    <CardContent className="p-6">
                        <Sparkles className="mx-auto h-12 w-12 text-primary mb-4" />
                        <h3 className="text-xl font-semibold text-foreground mb-1">ClipZ Editor</h3>
                        <p className="text-sm text-muted-foreground mb-4">
                          Welcome! Select a tool from the sidebar or pick a clip in the timeline to start editing.
                        </p>
                        <Button onClick={() => handleToolSelect('upload')} variant="outline">
                            Add Clips to Project
                        </Button>
                    </CardContent>
                </Card>
            )}
          </div>
        </div>
      }
      timeline={
        <Timeline 
            clips={clips} 
            selectedClipId={selectedClipId} 
            onSelectClip={setSelectedClipId} 
            onAddClip={handleAddClip}
        />
      }
    />
  );
}
