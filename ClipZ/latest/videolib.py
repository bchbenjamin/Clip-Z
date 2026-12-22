# --------- videolib.py ---------
# Video Editing Tools

from moviepy.editor import VideoFileClip, concatenate_videoclips
from tkinter import filedialog
import os


class VideoEditor:
    def merge_videos(self, video_paths):
        clips = []
        try:
            clips = [VideoFileClip(path) for path in video_paths]
            final_clip = concatenate_videoclips(clips)

            names = [os.path.splitext(os.path.basename(p))[0] for p in video_paths]
            default_name = f"merged_{'_'.join(names)}.mp4"

            output_path = filedialog.asksaveasfilename(
                defaultextension=".mp4",
                filetypes=[("MP4 files", "*.mp4")],
                initialfile=default_name
            )
            if output_path:
                final_clip.write_videofile(output_path, logger="bar")
        finally:
            for clip in clips:
                clip.close()

    def crop_video(self, video_path, x1, y1, x2, y2):
        clip = VideoFileClip(video_path)
        try:
            cropped = clip.crop(x1=x1, y1=y1, x2=x2, y2=y2)
            name = os.path.splitext(os.path.basename(video_path))[0]

            output_path = filedialog.asksaveasfilename(
                defaultextension=".mp4",
                filetypes=[("MP4 files", "*.mp4")],
                initialfile=f"cropped_{name}.mp4"
            )
            if output_path:
                cropped.write_videofile(output_path, logger="bar")
        finally:
            clip.close()

    def upscale_video(self, video_path, scale=2):
        clip = VideoFileClip(video_path)
        try:
            resized = clip.resize(scale)
            name = os.path.splitext(os.path.basename(video_path))[0]

            output_path = filedialog.asksaveasfilename(
                defaultextension=".mp4",
                filetypes=[("MP4 files", "*.mp4")],
                initialfile=f"upscaled_{name}.mp4"
            )
            if output_path:
                resized.write_videofile(output_path, logger="bar")
        finally:
            clip.close()
