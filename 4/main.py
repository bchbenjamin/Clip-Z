# ============================
# ClipZ: Lightweight Video Editor
# Modular OOP-Based Codebase
# ============================

# --------- main.py ---------
# App Launcher

from guilib import ClipZApp
import tkinter.messagebox as messagebox
import os

COMMON_PATH = "/Users/bchbe/OneDrive/Documents/B.E/BenjaminsPrograms/Python/Semester_2/IDT_Project/latest/"
os.chdir(COMMON_PATH)

try:
    app = ClipZApp()
    app.run()
except Exception as e:
    messagebox.showerror("Error", str(e))
    with open("ClipZ_errors.txt", "a") as log:
        log.write(str(e) + "\n")
