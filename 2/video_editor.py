import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter.ttk import Progressbar
from moviepy import VideoFileClip, concatenate_videoclips

class VideoEditorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Video Editor App")
        self.root.geometry("800x600")
        self.video_clips = []

        self.create_widgets()

    def create_widgets(self):
        # Menu
        menu = tk.Menu(self.root)
        self.root.config(menu=menu)
        file_menu = tk.Menu(menu, tearoff=0)
        menu.add_cascade(label="File", menu=file_menu)
        menu.add_checkbutton(label="Add Video",command=self.add_video)#####
        # file_menu.add_command(label="Add Video", command=self.add_video)
        menu.add_checkbutton(label="Export Video", command=self.export_video)
        # file_menu.add_separator()
        menu.add_checkbutton(label="Exit", command=self.root.quit)

        # Video List
        self.video_listbox = tk.Listbox(self.root, height=15)
        self.video_listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Controls
        controls_frame = tk.Frame(self.root)
        controls_frame.pack(fill=tk.X, padx=10, pady=10)

        # self.play_button = tk.Button(controls_frame, text="Play", command=self.play_video)
        self.play_button = tk.Button(controls_frame, text="Merge", command=self.merge_video)
        self.play_button.pack(side=tk.LEFT, padx=5)

        self.remove_button = tk.Button(controls_frame, text="Remove", command=self.remove_video)
        self.remove_button.pack(side=tk.LEFT, padx=5)

        self.progress = Progressbar(self.root, orient=tk.HORIZONTAL, length=100, mode='determinate')
        self.progress.pack(fill=tk.X, padx=10, pady=10)

    def add_video(self):
        file_path = filedialog.askopenfilename(filetypes=[("Video Files", "*.mp4;*.avi;*.mov")])
        if file_path:
            self.video_clips.append(VideoFileClip(file_path))
            self.video_listbox.insert(tk.END, file_path.split("/")[-1])

    def remove_video(self):
        selected = self.video_listbox.curselection()
        if selected:
            index = selected[0]
            self.video_listbox.delete(index)
            del self.video_clips[index]

    def play_video(self):
        try:
            selected = self.video_listbox.curselection()
            if selected:
                index = selected[0]
                clip = self.video_clips[index]
                clip.preview()
        except:
            messagebox.showerror("Error", "File not found! Please export the video to play it using system video viewer.")

    def merge_video(self):
        print(type(self.video_listbox.event_info))
        if not self.video_listbox.curselection():
            messagebox.showerror("Merge Error!", "No Video found to merge")
            return
        if messagebox.askokcancel("Merge Status", "File Merged successfully! Do you want to export the video?"):
            self.export_video()

    def export_video(self):
        if not self.video_clips:
            messagebox.showerror("Error", "No videos to export!")
            return

        output_path = filedialog.asksaveasfilename(defaultextension=".mp4", filetypes=[("MP4 files", "*.mp4")])
        if output_path:
            self.progress["value"] = 0
            self.root.update_idletasks()
            try:
                final_clip = concatenate_videoclips(self.video_clips)
                final_clip.write_videofile(output_path, codec="libx264")
                self.progress["value"] = 100
                messagebox.showinfo("Success", "Video exported successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to export video: {e}")
