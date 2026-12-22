# --------- guilib.py ---------
# GUI Logic using Tkinter

import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from tkinter import ttk  # For future enhancements if needed
from PIL import Image, ImageTk
import os
from videolib import VideoEditor
from audiolib import AudioEditor
from effects import VideoEffects

COMMON_PATH = "/Users/bchbe/OneDrive/Documents/B.E/BenjaminsPrograms/Python/Semester_2/IDT_Project/latest/"

class ClipZApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("ClipZ Video Editor")
        self.root.geometry("800x600")
        # self.root.iconbitmap(COMMON_PATH + "ClipZ_Logo.ico")
        self.logo_img = ImageTk.PhotoImage(Image.open(COMMON_PATH + "logo.png"))
        self.root.tk.call('wm', 'iconphoto', self.root._w, self.logo_img)
        self.video_files = []
        self.video_editor = VideoEditor()
        self.audio_editor = AudioEditor()
        self.effects = VideoEffects()
        self.setup_ui()

    def setup_ui(self):
        # Set background image
        bg_img = Image.open(COMMON_PATH + "background.png").resize((800, 600))
        self.bg_photo = ImageTk.PhotoImage(bg_img)
        bg_label = tk.Label(self.root, image=self.bg_photo)
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        
        # Display logo at the top
        logo = Image.open(COMMON_PATH + "logo.png").resize((100, 100))
        self.logo_img = ImageTk.PhotoImage(logo)
        logo_label = tk.Label(self.root, image=self.logo_img, bg="#ffffff")
        logo_label.grid(row=0, column=0, columnspan=2, pady=10)

        # Create a frame for buttons using grid layout
        button_frame = tk.Frame(self.root, bg="#ffffff")
        button_frame.grid(row=1, column=0, columnspan=2, padx=10, pady=10)

        btn_add_videos = tk.Button(button_frame, text="Add Videos", command=self.load_videos, width=15)
        btn_merge_videos = tk.Button(button_frame, text="Merge Videos", command=self.merge_videos, width=15)
        btn_crop_video = tk.Button(button_frame, text="Crop Video", command=self.crop_video, width=15)
        btn_add_music = tk.Button(button_frame, text="Add Music", command=self.add_music, width=15)
        btn_apply_transition = tk.Button(button_frame, text="Apply Transition", command=self.apply_transition, width=15)
        btn_upscale_video = tk.Button(button_frame, text="Upscale Video", command=self.upscale_video, width=15)

        btn_add_videos.grid(row=0, column=0, padx=5, pady=5)
        btn_merge_videos.grid(row=0, column=1, padx=5, pady=5)
        btn_crop_video.grid(row=1, column=0, padx=5, pady=5)
        btn_add_music.grid(row=1, column=1, padx=5, pady=5)
        btn_apply_transition.grid(row=2, column=0, padx=5, pady=5)
        btn_upscale_video.grid(row=2, column=1, padx=5, pady=5)

        # Progress label to display operation progress in GUI
        self.progress_label = tk.Label(self.root, text="", bg="#ffffff", fg="black", font=("Helvetica", 10))
        self.progress_label.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

    def update_progress(self, message):
        self.progress_label.config(text=message)
        self.root.update_idletasks()

    def load_videos(self):
        files = filedialog.askopenfilenames(filetypes=[("MP4 files", "*.mp4")])
        self.video_files = list(files)
        self.update_progress(f"Loaded {len(files)} video(s).")
        messagebox.showinfo("Loaded", f"Loaded {len(files)} videos.")

    def merge_videos(self):
        if self.video_files:
            self.update_progress("Merging videos...")
            output = "merged_output.mp4"
            self.video_editor.merge_videos(self.video_files, output)
            self.update_progress("Merging complete!")
            messagebox.showinfo("Done", f"Videos merged into {output}")

    def crop_video(self):
        if self.video_files:
            self.update_progress("Cropping video...")
            self.video_editor.crop_video(self.video_files[0], "cropped_output.mp4", x1=50, y1=50, x2=400, y2=300)
            self.update_progress("Cropping complete!")
            messagebox.showinfo("Done", "Video cropped.")

    def add_music(self):
        audio = filedialog.askopenfilename(filetypes=[("MP3 files", "*.mp3")])
        if audio and self.video_files:
            self.update_progress("Adding background music...")
            self.audio_editor.add_background_music(self.video_files[0], audio, "with_music.mp4")
            self.update_progress("Music added!")
            messagebox.showinfo("Done", "Music added to video.")

    def apply_transition(self):
        if len(self.video_files) >= 2:
            self.update_progress("Applying transition...")
            self.effects.fade_transition(self.video_files[:2], "transition_output.mp4")
            self.update_progress("Transition applied!")
            messagebox.showinfo("Done", "Transition applied.")

    def upscale_video(self):
        if self.video_files:
            self.update_progress("Upscaling video...")
            try:
                scale_input = simpledialog.askstring("Scale Factor", "Enter scale factor (e.g., 2 for double resolution):")
                scale_factor = float(scale_input) if scale_input else 2.0
            except ValueError:
                self.update_progress("Invalid scale factor!")
                messagebox.showerror("Error", "Invalid scale factor!")
                return
            self.video_editor.upscale_video(self.video_files[0], "upscaled_output.mp4", scale=scale_factor)
            self.update_progress("Upscaling complete!")
            messagebox.showinfo("Done", "Video upscaled.")

    def run(self):
        self.root.mainloop()
