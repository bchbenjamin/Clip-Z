# --------- videolib.py ---------
# Video Editing Tools

from moviepy.editor import VideoFileClip, concatenate_videoclips
from tkinter import filedialog

class VideoEditor:
    def merge_videos(self, video_paths):
        clips = [VideoFileClip(path) for path in video_paths]
        final_clip = concatenate_videoclips(clips)

        output_path = filedialog.asksaveasfilename(defaultextension=".mp4",
                                                   filetypes=[("MP4 files", "*.mp4")],
                                                   initialfile=f"merged_{'_'.join([path.split('/')[-1].split('.')[0] for path in video_paths])}.mp4")

        if output_path:
            final_clip.write_videofile(output_path)

    def crop_video(self, video_path, x1, y1, x2, y2):
        clip = VideoFileClip(video_path).crop(x1=x1, y1=y1, x2=x2, y2=y2)
        output_path = filedialog.asksaveasfilename(defaultextension=".mp4",
                                                   filetypes=[("MP4 files", "*.mp4")],
                                                   initialfile=f"cropped_{video_path.split('/')[-1].split('.')[0]}.mp4")
        if output_path:
            clip.write_videofile(output_path)

    def upscale_video(self, video_path, scale=2):
        clip = VideoFileClip(video_path).resize(scale)
        output_path = filedialog.asksaveasfilename(defaultextension=".mp4",
                                                   filetypes=[("MP4 files", "*.mp4")],
                                                   initialfile=f"upscaled_{video_path.split('/')[-1].split('.')[0]}.mp4")
        if output_path:
            clip.write_videofile(output_path)
