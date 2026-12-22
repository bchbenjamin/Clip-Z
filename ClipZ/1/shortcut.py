import os
import sys

DESKTOP_PATH = r"C:\Users\bchbe\OneDrive\Desktop"
SCRIPT_DIR = r"C:\Users\bchbe\OneDrive\Documents\B.E\BenjaminsPrograms\Python\IDT project\1"

def create_shortcut():
    # Create a batch file shortcut
    bat_path = os.path.join(DESKTOP_PATH, "VideoEditorApp.bat")
    
    with open(bat_path, "w") as f:
        f.write(f'@echo off\n'
                f'cd /d "{SCRIPT_DIR}"\n'
                f'"{sys.executable}" "{os.path.join(SCRIPT_DIR, "main.py")}"\n'
                f'pause')
    
    return bat_path

if __name__ == '__main__':
    try:
        shortcut_path = create_shortcut()
        print(f"Created BAT shortcut at: {shortcut_path}")
        print("Double-click this file to run the app")
    except Exception as e:
        print(f"Error: {str(e)}")
    input("Press Enter to exit...")

BAD_CODE = ['''import os
import sys
import subprocess

def create_bat_shortcut():
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    bat_path = os.path.join(desktop, "VideoEditorApp.bat")
    
    python_exe = sys.executable
    main_script = os.path.join(os.path.dirname(__file__), "main.py")
    
    with open(bat_path, "w") as f:
        f.write(f'@echo off\n"{python_exe}" "{main_script}"\npause')
        
    print(f"Created BAT file at: {bat_path}")

if __name__ == '__main__':
    create_bat_shortcut()
    input("Press Enter to exit...")''',

'''import os
import sys
import win32com.client
from win32com.shell import shell

def create_shortcut():
    try:
        # Get correct desktop path using shell API
        desktop = shell.SHGetFolderPath(0, shellcon.CSIDL_DESKTOP, None, 0)
        
        # Path configuration
        python_exe = sys.executable
        script_dir = os.path.dirname(os.path.abspath(__file__))
        main_script = os.path.join(script_dir, 'main.py')
        shortcut_path = os.path.join(desktop, 'VideoEditorApp.lnk')

        print(f"Attempting to create shortcut at: {shortcut_path}")
        print(f"Python executable: {python_exe}")
        print(f"Main script location: {main_script}")

        # Create shortcut
        winshell = win32com.client.Dispatch("WScript.Shell")
        shortcut = winshell.CreateShortCut(shortcut_path)
        shortcut.TargetPath = python_exe
        shortcut.Arguments = f'"{main_script}"'
        shortcut.WorkingDirectory = script_dir
        shortcut.IconLocation = python_exe
        shortcut.save()

        # Verify creation
        if os.path.exists(shortcut_path):
            print(f"Success! Shortcut created at: {shortcut_path}")
            return True
        else:
            print("Failed to create shortcut - unknown error")
            return False

    except Exception as e:
        print(f"Error in create_shortcut: {str(e)}")
        return False

if __name__ == '__main__':
    try:
        import pythoncom
        pythoncom.CoInitialize()
        
        if create_shortcut():
            input("Shortcut created successfully! Press Enter to exit.")
        else:
            input("Failed to create shortcut. Press Enter to exit.")
            
    except Exception as e:
        print(f"Main error: {str(e)}")
        input("Press Enter to exit.")''',

'''import os
import sys
import subprocess
def create_shortcut():
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    vbs_script = os.path.join(desktop, "create_shortcut.vbs")
    
    python_exe = sys.executable.replace("\\", "\\\\")
    main_script = os.path.join(os.path.dirname(__file__), "main.py").replace("\\", "\\\\")
    
    vbs_content = f\'\'\'
    Set ws = WScript.CreateObject("WScript.Shell")
    Set shortcut = ws.CreateShortcut("{desktop}\\\VideoEditorApp.lnk")
    shortcut.TargetPath = "{python_exe}"
    shortcut.Arguments = "{main_script}"
    shortcut.Save
    \'\'\'
    
    with open(vbs_script, "w") as f:
        f.write(vbs_content)
    
    subprocess.call(['cscript.exe', vbs_script])
    os.remove(vbs_script)

if __name__ == '__main__':
    create_shortcut()
    input("Shortcut created! Press Enter to exit")''',

'''import os
import sys
import win32com.client

def create_shortcut():
    # Get paths
    python_exe = sys.executable
    script_dir = os.path.dirname(os.path.abspath(__file__))
    main_script = os.path.join(script_dir, 'main.py')
    desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
    shortcut_path = os.path.join(desktop, 'VideoEditorApp.lnk')

    # Create shell instance
    shell = win32com.client.Dispatch('WScript.Shell')
    
    # Create shortcut object
    shortcut = shell.CreateShortCut(shortcut_path)
    
    # Configure shortcut properties
    shortcut.TargetPath = python_exe
    shortcut.Arguments = f'"{main_script}"'
    shortcut.WorkingDirectory = script_dir
    shortcut.Description = "Video Editor Application"
    shortcut.IconLocation = python_exe  # You can replace this with a custom icon path
    
    # Save the shortcut
    shortcut.save()

if __name__ == '__main__':
    try:
        create_shortcut()
        print("Successfully created shortcut on desktop!")
    except Exception as e:
        print(f"Error creating shortcut: {e}")
        print("Make sure you have pywin32 installed (pip install pywin32)")
# The above code creates a shortcut to the main.py script on the user's desktop.''']