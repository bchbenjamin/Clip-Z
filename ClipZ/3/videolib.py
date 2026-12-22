# --------- videolib.py ---------
# Video Editing Tools

from moviepy.editor import VideoFileClip, concatenate_videoclips

class VideoEditor:
    def merge_videos(self, video_paths, output_path):
        clips = [VideoFileClip(path) for path in video_paths]
        final_clip = concatenate_videoclips(clips)
        final_clip.write_videofile(output_path)

    def crop_video(self, video_path, output_path, x1, y1, x2, y2):
        clip = VideoFileClip(video_path).crop(x1=x1, y1=y1, x2=x2, y2=y2)
        clip.write_videofile(output_path)

    def upscale_video(self, video_path, output_path, scale=2):
        clip = VideoFileClip(video_path).resize(scale)
        clip.write_videofile(output_path)
