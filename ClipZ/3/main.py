# ============================
# ClipZ: Lightweight Video Editor
# Modular OOP-Based Codebase
# ============================

# --------- main.py ---------
# App Launcher

from guilib import ClipZApp
import tkinter.messagebox as messagebox

try:
    app = ClipZApp()
    app.run()
except Exception as e:
    messagebox.showerror("Error", str(e))
    with open("ClipZ_errors.txt", "a") as log:
        log.write(str(e) + "\n")

