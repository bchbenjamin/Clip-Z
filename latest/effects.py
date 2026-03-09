# --------- effects.py ---------
# Transitions and Video Effects

from moviepy.editor import concatenate_videoclips, VideoFileClip


class VideoEffects:
    def fade_transition(self, clips, output_path):
        clip1 = VideoFileClip(clips[0])
        clip2 = VideoFileClip(clips[1])
        try:
            faded1 = clip1.fadeout(1)
            faded2 = clip2.fadein(1)
            final = concatenate_videoclips([faded1, faded2])
            final.write_videofile(output_path, logger="bar")
        finally:
            clip1.close()
            clip2.close()

    def slide_transition(self, clips, output_path):
        # Slide effect is not natively supported by MoviePy; falls back to fade.
        self.fade_transition(clips, output_path)

    def remove_background(self, video_path, output_path):
        # Placeholder: background removal requires frame-by-frame processing.
        pass
