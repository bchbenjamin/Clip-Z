
'use server';
/**
 * @fileOverview AI flow for enhancing video clips.
 *
 * - enhanceClip - Suggests a professional title and description for a clip based on its thumbnail.
 */

import { ai } from '@/ai/genkit';
import { z } from 'genkit';

const EnhanceClipInputSchema = z.object({
  thumbnailUrl: z.string().describe("The URL of the clip's thumbnail."),
  currentName: z.string().optional().describe("The current name of the clip."),
});

const EnhanceClipOutputSchema = z.object({
  suggestedTitle: z.string().describe("A catchy, professional title for the clip."),
  suggestedDescription: z.string().describe("A brief, engaging description of the clip's content."),
});

export type EnhanceClipInput = z.infer<typeof EnhanceClipInputSchema>;
export type EnhanceClipOutput = z.infer<typeof EnhanceClipOutputSchema>;

export async function enhanceClip(input: EnhanceClipInput): Promise<EnhanceClipOutput> {
  return enhanceClipFlow(input);
}

const prompt = ai.definePrompt({
  name: 'enhanceClipPrompt',
  input: { schema: EnhanceClipInputSchema },
  output: { schema: EnhanceClipOutputSchema },
  prompt: `You are an expert video editor and social media strategist.
  
Given a video clip with the thumbnail at {{{thumbnailUrl}}} and current name "{{{currentName}}}", 
suggest a professional, catchy title and a brief description.

Assume the thumbnail accurately represents the video content. 
Make the suggestions high-quality and suitable for a professional video project.`,
});

const enhanceClipFlow = ai.defineFlow(
  {
    name: 'enhanceClipFlow',
    inputSchema: EnhanceClipInputSchema,
    outputSchema: EnhanceClipOutputSchema,
  },
  async (input) => {
    const { output } = await prompt(input);
    if (!output) throw new Error("AI failed to generate suggestions");
    return output;
  }
);
