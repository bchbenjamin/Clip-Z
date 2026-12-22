# --------- audiolib.py ---------
# Audio Editing Tools

from moviepy.editor import AudioFileClip, VideoFileClip
from tkinter import filedialog
import os


class AudioEditor:
    def add_background_music(self, video_path, audio_path, volume=0.2):
        video = VideoFileClip(video_path)
        audio = AudioFileClip(audio_path)
        try:
            scaled_audio = audio.volumex(volume)
            video = video.set_audio(scaled_audio)
            name = os.path.splitext(os.path.basename(video_path))[0]

            output_path = filedialog.asksaveasfilename(
                defaultextension=".mp4",
                filetypes=[("MP4 files", "*.mp4")],
                initialfile=f"music_{name}.mp4"
            )
            if output_path:
                video.write_videofile(output_path, logger="bar")
        finally:
            audio.close()
            video.close()

    def remove_audio(self, video_path):
        video = VideoFileClip(video_path)
        try:
            muted = video.without_audio()
            name = os.path.splitext(os.path.basename(video_path))[0]

            output_path = filedialog.asksaveasfilename(
                defaultextension=".mp4",
                filetypes=[("MP4 files", "*.mp4")],
                initialfile=f"mute_{name}.mp4"
            )
            if output_path:
                muted.write_videofile(output_path, logger="bar")
        finally:
            video.close()
