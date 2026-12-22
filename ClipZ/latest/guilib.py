# --------- guilib.py ---------
# GUI Logic using Tkinter

import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from tkinter import ttk
from PIL import Image, ImageTk
import os
import sys
import threading
from videolib import VideoEditor
from audiolib import AudioEditor
from effects import VideoEffects


def resource_path(relative_path):
    """Get the absolute path to a resource, works for dev and PyInstaller."""
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)


class ClipZApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("ClipZ Video Editor")
        self.root.geometry("960x640")
        self.root.minsize(800, 500)
        self.root.configure(bg="#1e1e1e")

        # Set window icon
        try:
            self.root.iconbitmap(resource_path("logo.ico"))
        except Exception:
            pass

        self.video_files = []

        self.video_editor = VideoEditor()
        self.audio_editor = AudioEditor()
        self.effects = VideoEffects()

        self.setup_style()
        self.setup_ui()
        self.setup_logo()

    def setup_style(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")
        style.configure("TFrame", background="#1e1e1e")
        style.configure("TLabel", background="#1e1e1e", foreground="#ffffff", font=("Segoe UI", 10))
        style.configure("Header.TLabel", background="#1e1e1e", foreground="#00bcd4", font=("Segoe UI", 11, "bold"))
        style.configure("TButton", background="#2e2e2e", foreground="#ffffff", relief="flat",
                         font=("Segoe UI", 10), padding=(12, 6))
        style.map("TButton", background=[("active", "#00bcd4")], foreground=[("active", "#000000")])
        style.configure("Accent.TButton", background="#00bcd4", foreground="#000000", relief="flat",
                         font=("Segoe UI", 10, "bold"), padding=(12, 6))
        style.map("Accent.TButton", background=[("active", "#0097a7")])
        style.configure("TProgressbar", background="#00bcd4", troughcolor="#2e2e2e")

    def setup_ui(self):
        # Menu Bar
        menu = tk.Menu(self.root, bg="#2e2e2e", fg="#ffffff", activebackground="#00bcd4",
                       activeforeground="#000000", tearoff=0)
        file_menu = tk.Menu(menu, tearoff=0, bg="#2e2e2e", fg="#ffffff",
                            activebackground="#00bcd4", activeforeground="#000000")
        file_menu.add_command(label="Add Videos", command=self.load_videos)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        menu.add_cascade(label="File", menu=file_menu)

        help_menu = tk.Menu(menu, tearoff=0, bg="#2e2e2e", fg="#ffffff",
                            activebackground="#00bcd4", activeforeground="#000000")
        help_menu.add_command(label="About", command=self.show_about)
        menu.add_cascade(label="Help", menu=help_menu)

        self.root.config(menu=menu)

        # Main Frame
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Left Panel - Video List
        left_frame = ttk.Frame(main_frame)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        ttk.Label(left_frame, text="Loaded Videos", style="Header.TLabel").pack(anchor=tk.W, pady=(0, 5))

        # Listbox with scrollbar
        list_container = ttk.Frame(left_frame)
        list_container.pack(fill=tk.BOTH, expand=True)

        scrollbar = tk.Scrollbar(list_container, bg="#2e2e2e", troughcolor="#1e1e1e")
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.video_listbox = tk.Listbox(
            list_container, bg="#2e2e2e", fg="#ffffff", selectbackground="#00bcd4",
            selectforeground="#000000", height=20, font=("Consolas", 10),
            borderwidth=0, highlightthickness=1, highlightcolor="#00bcd4",
            yscrollcommand=scrollbar.set
        )
        self.video_listbox.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.video_listbox.yview)

        # Remove button under list
        ttk.Button(left_frame, text="Remove Selected", command=self.remove_selected_video).pack(
            fill=tk.X, pady=(5, 0))

        # Right Panel - Controls
        right_frame = ttk.Frame(main_frame)
        right_frame.pack(side=tk.RIGHT, fill=tk.Y)

        ttk.Label(right_frame, text="Actions", style="Header.TLabel").pack(anchor=tk.W, pady=(0, 5))

        buttons = [
            ("Add Videos", self.load_videos, "Accent.TButton"),
            ("Merge Videos", self.merge_videos, "TButton"),
            ("Crop Video", self.crop_video, "TButton"),
            ("Upscale Video", self.upscale_video, "TButton"),
            ("Add Music", self.add_music, "TButton"),
            ("Remove Audio", self.remove_audio, "TButton"),
            ("Apply Transition", self.apply_transition, "TButton"),
        ]

        for text, command, btn_style in buttons:
            ttk.Button(right_frame, text=text, command=command, style=btn_style, width=18).pack(
                fill=tk.X, pady=4)

        # Bottom Status Bar
        status_frame = ttk.Frame(self.root)
        status_frame.pack(fill=tk.X, padx=10, pady=(0, 10))

        self.progress_label = ttk.Label(status_frame, text="Ready")
        self.progress_label.pack(fill=tk.X)

        self.progress_bar = ttk.Progressbar(status_frame, orient=tk.HORIZONTAL, mode='determinate')
        self.progress_bar.pack(fill=tk.X, pady=(3, 0))

    def setup_logo(self):
        """Loads and displays the application logo at the bottom-right."""
        try:
            logo_image = Image.open(resource_path("logo.png"))
            logo_image = logo_image.resize((80, 80), Image.Resampling.LANCZOS)
            self.logo_photo = ImageTk.PhotoImage(logo_image)

            logo_label = tk.Label(self.root, image=self.logo_photo, bg="#1e1e1e")
            logo_label.place(relx=0.99, rely=0.93, anchor="se")
        except Exception as e:
            print(f"Could not load logo: {e}")

    def update_progress(self, message, progress=0):
        self.progress_label.config(text=message)
        self.progress_bar["value"] = progress
        self.root.update_idletasks()

    def _get_selected_video(self):
        """Returns the path of the currently selected video, or the first loaded video."""
        selection = self.video_listbox.curselection()
        if selection:
            return self.video_files[selection[0]]
        if self.video_files:
            return self.video_files[0]
        return None

    def _run_in_thread(self, task_func, success_msg, error_msg_prefix):
        """Run a video processing task in a background thread to keep UI responsive."""
        def wrapper():
            try:
                task_func()
                self.root.after(0, lambda: self.update_progress(success_msg, 100))
                self.root.after(0, lambda: messagebox.showinfo("Done", success_msg))
            except Exception as e:
                self.root.after(0, lambda: self.update_progress(f"Error: {e}", 0))
                self.root.after(0, lambda: messagebox.showerror("Error", f"{error_msg_prefix}\n{e}"))

        threading.Thread(target=wrapper, daemon=True).start()

    def load_videos(self):
        files = filedialog.askopenfilenames(
            title="Select Video Files",
            filetypes=[("Video files", "*.mp4 *.avi *.mkv *.mov *.wmv"), ("MP4 files", "*.mp4"), ("All files", "*.*")]
        )
        if not files:
            return
        for f in files:
            if f not in self.video_files:
                self.video_files.append(f)
                self.video_listbox.insert(tk.END, os.path.basename(f))
        self.update_progress(f"Loaded {len(self.video_files)} video(s) total.", 0)

    def remove_selected_video(self):
        selection = self.video_listbox.curselection()
        if not selection:
            messagebox.showwarning("No Selection", "Select a video from the list to remove.")
            return
        idx = selection[0]
        self.video_listbox.delete(idx)
        self.video_files.pop(idx)
        self.update_progress(f"{len(self.video_files)} video(s) loaded.", 0)

    def merge_videos(self):
        if len(self.video_files) < 2:
            messagebox.showwarning("Not Enough Videos", "Load at least 2 videos to merge.")
            return
        self.update_progress("Merging videos...", 25)

        def task():
            self.video_editor.merge_videos(self.video_files)

        self._run_in_thread(task, "Videos merged successfully!", "Failed to merge videos:")

    def crop_video(self):
        video = self._get_selected_video()
        if not video:
            messagebox.showwarning("No Video", "Load a video first.")
            return
        crop_str = simpledialog.askstring(
            "Crop Coordinates",
            "Enter crop region as: x1, y1, x2, y2\n(e.g. 50, 50, 400, 300)",
            parent=self.root
        )
        if not crop_str:
            return
        try:
            coords = [int(c.strip()) for c in crop_str.split(",")]
            if len(coords) != 4:
                raise ValueError("Need exactly 4 values")
            x1, y1, x2, y2 = coords
        except ValueError as e:
            messagebox.showerror("Invalid Input", f"Could not parse crop coordinates.\n{e}")
            return

        self.update_progress("Cropping video...", 25)

        def task():
            self.video_editor.crop_video(video, x1, y1, x2, y2)

        self._run_in_thread(task, "Video cropped successfully!", "Failed to crop video:")

    def add_music(self):
        video = self._get_selected_video()
        if not video:
            messagebox.showwarning("No Video", "Load a video first.")
            return
        audio = filedialog.askopenfilename(
            title="Select Audio File",
            filetypes=[("Audio files", "*.mp3 *.wav *.ogg *.aac"), ("MP3 files", "*.mp3"), ("All files", "*.*")]
        )
        if not audio:
            return
        self.update_progress("Adding background music...", 25)

        def task():
            self.audio_editor.add_background_music(video, audio)

        self._run_in_thread(task, "Music added successfully!", "Failed to add music:")

    def remove_audio(self):
        video = self._get_selected_video()
        if not video:
            messagebox.showwarning("No Video", "Load a video first.")
            return
        self.update_progress("Removing audio...", 25)

        def task():
            self.audio_editor.remove_audio(video)

        self._run_in_thread(task, "Audio removed successfully!", "Failed to remove audio:")

    def apply_transition(self):
        if len(self.video_files) < 2:
            messagebox.showwarning("Not Enough Videos", "Load at least 2 videos to apply a transition.")
            return
        output_path = filedialog.asksaveasfilename(
            title="Save Transitioned Video",
            defaultextension=".mp4",
            filetypes=[("MP4 files", "*.mp4")],
            initialfile="transition_output.mp4"
        )
        if not output_path:
            self.update_progress("Transition cancelled.", 0)
            return
        self.update_progress("Applying fade transition...", 25)

        def task():
            self.effects.fade_transition(self.video_files[:2], output_path)

        self._run_in_thread(task, "Transition applied successfully!", "Failed to apply transition:")

    def upscale_video(self):
        video = self._get_selected_video()
        if not video:
            messagebox.showwarning("No Video", "Load a video first.")
            return
        scale_input = simpledialog.askstring(
            "Scale Factor",
            "Enter upscale factor (e.g. 1.5, 2):",
            parent=self.root
        )
        if not scale_input:
            return
        try:
            scale_factor = float(scale_input)
            if scale_factor <= 0:
                raise ValueError("Scale must be positive")
        except ValueError as e:
            messagebox.showerror("Invalid Input", f"Invalid scale factor.\n{e}")
            return
        self.update_progress("Upscaling video...", 25)

        def task():
            self.video_editor.upscale_video(video, scale=scale_factor)

        self._run_in_thread(task, "Video upscaled successfully!", "Failed to upscale video:")

    def show_about(self):
        messagebox.showinfo(
            "About ClipZ",
            "ClipZ Video Editor\n\n"
            "A lightweight desktop video editor.\n"
            "Built with Python, Tkinter, and MoviePy.\n\n"
            "Features: Merge, Crop, Upscale, Add/Remove Audio, Fade Transitions."
        )

    def run(self):
        self.root.mainloop()
