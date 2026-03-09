# ClipZ Video Editor

ClipZ is a lightweight desktop video editor built with Python. It provides an intuitive dark-themed interface for common video editing tasks such as merging clips, cropping, upscaling, adding or removing audio, and applying fade transitions.

---

## Features

| Feature | Description |
|---|---|
| **Merge Videos** | Concatenate multiple video files into a single output |
| **Crop Video** | Trim a video to a user-defined rectangular region |
| **Upscale Video** | Resize a video by a custom scale factor |
| **Add Background Music** | Overlay an audio track onto a video with adjustable volume |
| **Remove Audio** | Strip the audio stream from a video entirely |
| **Fade Transition** | Apply fade-out/fade-in transitions between two clips |

## Tech Stack

- **GUI** - Tkinter with ttk (dark theme, Segoe UI typography, cyan accents)
- **Video Processing** - MoviePy (FFmpeg-backed)
- **Image Handling** - Pillow (PIL)
- **Packaging** - PyInstaller (single-file `.exe`)

## Project Structure

```
latest/
├── main.py            # Application entry point
├── guilib.py          # GUI logic (ClipZApp class)
├── videolib.py        # Video editing operations (merge, crop, upscale)
├── audiolib.py        # Audio operations (add music, remove audio)
├── effects.py         # Transition effects (fade, slide placeholder)
├── logo.png           # Application logo displayed in the UI
├── logo.ico           # Windows icon for the executable
├── requirements.txt   # Python dependencies
├── ClipZ.spec         # PyInstaller build specification
├── build.bat          # One-click build script (install + compile + shortcut)
└── dist/
    └── ClipZ.exe      # Compiled standalone executable
```

## Requirements

- Python 3.10 or later
- Windows 10/11

### Python Packages

Listed in `requirements.txt`:

```
moviepy==1.0.3
Pillow>=9.0.0
pyinstaller>=6.0.0
imageio-ffmpeg>=0.4.7
```

## Quick Start

### Run from Source

```bash
cd latest
pip install -r requirements.txt
python main.py
```

### Build the Executable

Double-click **`build.bat`** or run it from a terminal. The script will:

1. Install all Python dependencies from `requirements.txt`
2. Clean any previous build artifacts
3. Compile `ClipZ.exe` using PyInstaller (single-file, no console window)
4. Create a **desktop shortcut** pointing to the built executable

The compiled binary is placed in `latest/dist/ClipZ.exe`.

## Usage

1. Launch ClipZ (either `python main.py` or the compiled `.exe`).
2. Click **Add Videos** to load one or more video files (`.mp4`, `.avi`, `.mkv`, `.mov`, `.wmv`).
3. Select a video in the list (or let it default to the first loaded).
4. Choose an action from the right-hand panel:
   - **Merge Videos** - requires 2+ loaded videos
   - **Crop Video** - prompts for `x1, y1, x2, y2` coordinates
   - **Upscale Video** - prompts for a numeric scale factor
   - **Add Music** - opens a file picker for the audio track
   - **Remove Audio** - strips audio from the selected video
   - **Apply Transition** - fade transition between the first two loaded clips
5. Each action opens a **Save As** dialog for the output file.
6. Progress is shown in the status bar at the bottom of the window.

### OR

Just double-click `latest/build.bat`. It handles everything automatically - dependency installation, compilation into `dist/ClipZ.exe`, and creating a desktop shortcut called "ClipZ Video Editor".

## Architecture

ClipZ follows a modular design with separation between the UI layer and processing logic:

- **`guilib.py`** handles all user interaction, window layout, and delegates work to the backend classes via background threads to keep the UI responsive.
- **`videolib.py`**, **`audiolib.py`**, and **`effects.py`** each encapsulate a category of operations and manage MoviePy clip lifecycles with proper cleanup.
- **`resource_path()`** in `guilib.py` resolves asset paths correctly whether running from source or from a PyInstaller bundle.

## License

This project is for educational purposes.
