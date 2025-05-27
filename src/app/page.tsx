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
import { Textarea } from "@/components/ui/textarea";
import { Slider } from "@/components/ui/slider";
import { FileSymlink, Scissors, Sparkles, Check, X } from "lucide-react";
import React, { useState } from "react";

type ToolId = "crop" | "bg-remove" | "upscale" | "audio" | "transitions" | null;

export default function ClipZPage() {
  const [activeTool, setActiveTool] = useState<ToolId>(null);

  const handleToolSelect = (toolId: ToolId) => {
    setActiveTool(activeTool === toolId ? null : toolId);
  };

  const renderToolPanel = () => {
    if (!activeTool) return null;

    let panelContent;
    let panelTitle = "";
    let panelDescription = "";

    switch (activeTool) {
      case "crop":
        panelTitle = "Crop Video";
        panelDescription = "Adjust dimensions or select an aspect ratio.";
        panelContent = (
          <div className="grid gap-4">
            <div className="grid grid-cols-2 gap-4">
              <div><Label htmlFor="crop-width">Width (px)</Label><Input id="crop-width" type="number" placeholder="1920" /></div>
              <div><Label htmlFor="crop-height">Height (px)</Label><Input id="crop-height" type="number" placeholder="1080" /></div>
            </div>
            <div>
              <Label htmlFor="aspect-ratio">Aspect Ratio</Label>
              <Select>
                <SelectTrigger id="aspect-ratio"><SelectValue placeholder="Original" /></SelectTrigger>
                <SelectContent>
                  <SelectItem value="original">Original</SelectItem>
                  <SelectItem value="16:9">16:9 (Widescreen)</SelectItem>
                  <SelectItem value="9:16">9:16 (Vertical)</SelectItem>
                  <SelectItem value="1:1">1:1 (Square)</SelectItem>
                  <SelectItem value="4:3">4:3 (Standard)</SelectItem>
                  <SelectItem value="custom">Custom</SelectItem>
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
              <Switch id="enable-bg-remove" />
              <Label htmlFor="enable-bg-remove">Enable Background Removal</Label>
            </div>
            <div>
              <Label htmlFor="bg-color">Replacement Color (Hex)</Label>
              <Input id="bg-color" placeholder="#00FF00" defaultValue="#FFFFFF" />
            </div>
            <div>
              <Label htmlFor="bg-image">Replacement Image</Label>
              <Input id="bg-image" type="file" accept="image/*" />
            </div>
          </div>
        );
        break;
      case "upscale":
        panelTitle = "Resolution Upscaling";
        panelDescription = "Enhance video resolution using interpolation.";
        panelContent = (
           <div className="grid gap-4">
            <Label htmlFor="upscale-factor">Upscale Factor</Label>
            <Select defaultValue="2x">
              <SelectTrigger id="upscale-factor"><SelectValue /></SelectTrigger>
              <SelectContent>
                <SelectItem value="1.5x">1.5x</SelectItem>
                <SelectItem value="2x">2x</SelectItem>
                <SelectItem value="3x">3x (May be slow)</SelectItem>
                <SelectItem value="4x">4x (Experimental)</SelectItem>
              </SelectContent>
            </Select>
            <div className="flex items-center space-x-2">
              <Switch id="sharpen-filter" defaultChecked/>
              <Label htmlFor="sharpen-filter">Apply Sharpening Filter</Label>
            </div>
          </div>
        );
        break;
      case "audio":
        panelTitle = "Manage Audio";
        panelDescription = "Add background music or adjust clip volume.";
        panelContent = (
          <div className="grid gap-4">
              <div>
                <Label htmlFor="bg-music">Background Music</Label>
                <Input id="bg-music" type="file" accept="audio/*" />
              </div>
              <div>
                <Label htmlFor="master-volume">Master Volume: <span className="text-primary font-semibold">75%</span></Label>
                <Slider id="master-volume" defaultValue={[75]} max={100} step={1} />
              </div>
              <div className="flex items-center space-x-2">
                <Switch id="normalize-audio"/>
                <Label htmlFor="normalize-audio">Normalize Audio Levels</Label>
              </div>
          </div>
        );
        break;
      case "transitions":
        panelTitle = "Video Transitions";
        panelDescription = "Add transitions between clips.";
        panelContent = (
          <div className="grid gap-4">
            <Label htmlFor="transition-type">Default Transition Type</Label>
            <Select defaultValue="fade">
              <SelectTrigger id="transition-type"><SelectValue /></SelectTrigger>
              <SelectContent>
                <SelectItem value="none">None</SelectItem>
                <SelectItem value="fade">Fade (Crossfade)</SelectItem>
                <SelectItem value="slide-left">Slide Left</SelectItem>
                <SelectItem value="slide-right">Slide Right</SelectItem>
                <SelectItem value="wipe-up">Wipe Up</SelectItem>
              </SelectContent>
            </Select>
            <div>
              <Label htmlFor="transition-duration">Transition Duration (ms): <span className="text-primary font-semibold">500ms</span></Label>
              <Slider id="transition-duration" defaultValue={[500]} min={100} max={2000} step={50} />
            </div>
          </div>
        );
        break;
      default:
        panelContent = <p>Select a tool to see its options.</p>;
    }

    return (
        <Card className="shadow-lg h-full flex flex-col">
            <CardHeader>
                 <CardTitle className="text-lg">{panelTitle}</CardTitle>
                 <CardDescription className="text-sm">{panelDescription}</CardDescription>
            </CardHeader>
            <CardContent className="flex-1 overflow-y-auto">
              {panelContent}
            </CardContent>
            <CardFooter className="border-t pt-4">
                <Button className="w-full bg-primary hover:bg-primary/90 text-primary-foreground">
                    <Check className="mr-2 h-4 w-4" /> Apply Changes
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
            <VideoPreview />
          </div>
          <div className="lg:col-span-1 h-full min-h-[300px]">
            {activeTool ? renderToolPanel() : (
                <Card className="h-full flex flex-col items-center justify-center text-center bg-muted/20 border-2 border-dashed border-border/60 shadow-inner rounded-xl">
                    <CardContent className="p-6">
                        <Sparkles className="mx-auto h-12 w-12 text-primary mb-4" />
                        <h3 className="text-xl font-semibold text-foreground mb-1">ClipZ Editor</h3>
                        <p className="text-sm text-muted-foreground">
                          Welcome! Select a tool from the sidebar on the left to start editing your video.
                        </p>
                    </CardContent>
                </Card>
            )}
          </div>
        </div>
      }
      timeline={<Timeline />}
    />
  );
}
