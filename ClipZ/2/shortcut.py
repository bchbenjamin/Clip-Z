import os
import winshell

DESKTOP_PATH = winshell.desktop()  # Get the desktop path
SCRIPT_DIR = r"C:\Users\bchbe\OneDrive\Documents\B.E\BenjaminsPrograms\Python\Semester 2\IDT project\2"  # Your script directory
ICON_PATH = os.path.join(SCRIPT_DIR, "video_icon.ico")  # Path to your .ico file

def create_shortcut():
    shortcut_path = os.path.join(DESKTOP_PATH, "ClipZ.lnk")
    
    with winshell.shortcut(shortcut_path) as shortcut:
        shortcut.path = os.path.join(SCRIPT_DIR, "ClipZ_Installer.bat")  # Path to Python executable
        shortcut.arguments = os.path.join(SCRIPT_DIR, "main.py")  # Run main.py
        shortcut.working_directory = SCRIPT_DIR
        shortcut.icon_location = (ICON_PATH, 0)  # Attach the icon
    
    return shortcut_path

try:        
    shortcut_path = create_shortcut()
    print(f"Shortcut created at: {shortcut_path}")
except Exception as e:
    print(f"Error: {e}")
    input("Press Enter to exit...")
