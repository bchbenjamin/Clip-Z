# --------- audiolib.py ---------
# Audio Editing Tools

from moviepy.editor import AudioFileClip, VideoFileClip

class AudioEditor:
    def add_background_music(self, video_path, audio_path, output_path, volume=0.2):
        video = VideoFileClip(video_path)
        audio = AudioFileClip(audio_path).volumex(volume)
        video = video.set_audio(audio)
        video.write_videofile(output_path)

    def remove_audio(self, video_path, output_path):
        video = VideoFileClip(video_path).without_audio()
        video.write_videofile(output_path)
