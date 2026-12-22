# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec file for ClipZ Video Editor.
Run with:  pyinstaller ClipZ.spec
"""

import os
import sys

block_cipher = None

# Locate ffmpeg binary bundled by imageio-ffmpeg
try:
    import imageio_ffmpeg
    ffmpeg_exe = imageio_ffmpeg.get_ffmpeg_exe()
    ffmpeg_data = [(ffmpeg_exe, '.')]
except Exception:
    ffmpeg_data = []

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=ffmpeg_data,
    datas=[
        ('logo.png', '.'),
        ('logo.ico', '.'),
    ],
    hiddenimports=[
        'moviepy',
        'moviepy.editor',
        'moviepy.video',
        'moviepy.video.fx.all',
        'moviepy.audio',
        'moviepy.audio.fx.all',
        'imageio_ffmpeg',
        'imageio_ffmpeg.binaries',
        'PIL',
        'PIL.Image',
        'PIL.ImageTk',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    cipher=block_cipher,
)

pyz = PYZ(a.pure, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='ClipZ',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    icon='logo.ico',
)
