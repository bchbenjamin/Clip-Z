from tkinter import *
from video_editor import VideoEditorApp
from shortcut import create_shortcut

'''try:
    create_shortcut()
    print("Successfully created shortcut on desktop!")
except Exception as e:
    print(f"Error creating shortcut: {e}")
    print("Make sure you have pywin32 installed (pip install pywin32)")'''

root = Tk()
app = VideoEditorApp(root)
root.mainloop()