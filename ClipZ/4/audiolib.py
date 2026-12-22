# --------- audiolib.py ---------
# Audio Editing Tools

from moviepy.editor import AudioFileClip, VideoFileClip
from tkinter import filedialog

class AudioEditor:
    def add_background_music(self, video_path, audio_path, volume=0.2):
        video = VideoFileClip(video_path)
        audio = AudioFileClip(audio_path).volumex(volume)
        video = video.set_audio(audio)

        output_path = filedialog.asksaveasfilename(defaultextension=".mp4",
                                                   filetypes=[("MP4 files", "*.mp4")],
                                                   initialfile=f"music_{video_path.split('/')[-1].split('.')[0]}.mp4")
        if output_path:
            video.write_videofile(output_path)

    def remove_audio(self, video_path):
        video = VideoFileClip(video_path).without_audio()
        output_path = filedialog.asksaveasfilename(defaultextension=".mp4",
                                                   filetypes=[("MP4 files", "*.mp4")],
                                                   initialfile=f"mute_{video_path.split('/')[-1].split('.')[0]}.mp4")
        if output_path:
            video.write_videofile(output_path)
