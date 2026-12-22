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
os.chdir(COMMON_PATH)

class ClipZApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("ClipZ Video Editor - Dark Theme")
        self.root.geometry("900x600")
        self.root.configure(bg="#1e1e1e")
        self.video_files = []

        self.video_editor = VideoEditor()
        self.audio_editor = AudioEditor()
        self.effects = VideoEffects()

        self.setup_style()
        self.setup_ui()
        self.setup_logo()  # Add logo setup

    def setup_style(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure("TFrame", background="#1e1e1e")
        style.configure("TLabel", background="#1e1e1e", foreground="#ffffff")
        style.configure("TButton", background="#2e2e2e", foreground="#ffffff", relief="flat")
        style.map("TButton", background=[("active", "#00bcd4")])
        style.configure("TProgressbar", background="#00bcd4")

    def setup_ui(self):
        # Menu Bar
        menu = tk.Menu(self.root, bg="#1e1e1e", fg="#ffffff", tearoff=0)
        file_menu = tk.Menu(menu, tearoff=0, bg="#1e1e1e", fg="#ffffff")
        file_menu.add_command(label="Add Videos", command=self.load_videos)
        file_menu.add_command(label="Exit", command=self.root.quit)
        menu.add_cascade(label="File", menu=file_menu)
        self.root.config(menu=menu)

        # Main Frame
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Video List Section
        left_frame = ttk.Frame(main_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        ttk.Label(left_frame, text="Loaded Videos").pack(anchor=tk.W)
        self.video_listbox = tk.Listbox(left_frame, bg="#2e2e2e", fg="#ffffff", selectbackground="#00bcd4", height=20)
        self.video_listbox.pack(fill=tk.BOTH, expand=True)

        # Controls Section
        right_frame = ttk.Frame(main_frame)
        right_frame.pack(side=tk.RIGHT, fill=tk.Y)

        ttk.Label(right_frame, text="Actions").pack(anchor=tk.W)

        button_texts = [
            ("Merge Videos", self.merge_videos),
            ("Crop Video", self.crop_video),
            ("Add Music", self.add_music),
            ("Apply Transition", self.apply_transition),
            ("Upscale Video", self.upscale_video),
            ("Add Video", self.load_videos)
        ]

        for text, command in button_texts:
            ttk.Button(right_frame, text=text, command=command).pack(fill=tk.X, pady=5)

        # Progress Label + Bar
        self.progress_label = ttk.Label(self.root, text="")
        self.progress_label.pack(fill=tk.X, padx=10)

        self.progress_bar = ttk.Progressbar(self.root, orient=tk.HORIZONTAL, mode='determinate')
        self.progress_bar.pack(fill=tk.X, padx=10, pady=5)

    def setup_logo(self):
        """Loads and displays the application logo at the bottom-right."""
        try:
            logo_image = Image.open("logo.png")
            logo_image = logo_image.resize((100, 100), Image.Resampling.LANCZOS)
            self.logo_photo = ImageTk.PhotoImage(logo_image)

            logo_label = tk.Label(self.root, image=self.logo_photo, bg="#1e1e1e")
            logo_label.place(relx=0.99, rely=0.9, anchor="se")  # Bottom-right placement
        except Exception as e:
            print(f"Error loading logo: {e}")

    def update_progress(self, message, progress=0):
        self.progress_label.config(text=message)
        self.progress_bar["value"] = progress
        self.root.update_idletasks()

    def load_videos(self):
        files = filedialog.askopenfilenames(filetypes=[("MP4 files", "*.mp4")])
        self.video_files = list(files)
        self.video_listbox.delete(0, tk.END)
        for f in self.video_files:
            self.video_listbox.insert(tk.END, f.split("/")[-1])
        self.update_progress(f"Loaded {len(files)} video(s).", 0)
        messagebox.showinfo("Loaded", f"Loaded {len(files)} videos.")

    def merge_videos(self):
        if self.video_files:
            self.update_progress("Merging videos...", 25)
            self.video_editor.merge_videos(self.video_files)
            self.update_progress("Merging complete!", 100)
            messagebox.showinfo("Done", "Videos merged successfully.")

    def crop_video(self):
        if self.video_files:
            self.update_progress("Cropping video...", 25)
            self.video_editor.crop_video(self.video_files[0], 50, 50, 400, 300)
            self.update_progress("Cropping complete!", 100)
            messagebox.showinfo("Done", "Video cropped successfully.")

    def add_music(self):
        audio = filedialog.askopenfilename(filetypes=[("MP3 files", "*.mp3")])
        if audio and self.video_files:
            self.update_progress("Adding background music...", 25)
            self.audio_editor.add_background_music(self.video_files[0], audio)
            self.update_progress("Music added!", 100)
            messagebox.showinfo("Done", "Music added successfully.")

    def apply_transition(self):
        if len(self.video_files) >= 2:
            self.update_progress("Applying transition...", 25)
            output_path = filedialog.asksaveasfilename(
                defaultextension=".mp4",
                filetypes=[("MP4 files", "*.mp4")],
                initialfile=f"fade_{self.video_files[0].split('/')[-1].split('.')[0]}_{self.video_files[1].split('/')[-1].split('.')[0]}.mp4"
            )
            if output_path:
                self.effects.fade_transition(self.video_files[:2], output_path)
                self.update_progress("Transition applied!", 100)
                messagebox.showinfo("Done", "Transition applied successfully.")
            else:
                self.update_progress("Transition cancelled", 0)

    def upscale_video(self):
        if self.video_files:
            try:
                scale_input = simpledialog.askstring("Scale Factor", "Enter scale factor (e.g., 2):")
                scale_factor = float(scale_input)
            except ValueError:
                self.update_progress("Invalid scale factor!", 0)
                messagebox.showerror("Error", "Invalid scale factor!")
                return
            self.update_progress("Upscaling video...", 25)
            self.video_editor.upscale_video(self.video_files[0], scale=scale_factor)
            self.update_progress("Upscaling complete!", 100)
            messagebox.showinfo("Done", "Video upscaled successfully.")

    def run(self):
        self.root.mainloop()
