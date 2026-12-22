@echo off
title ClipZ Video Editor - Build Script
echo ============================================================
echo          ClipZ Video Editor - Automated Build
echo ============================================================
echo.

:: Navigate to script directory
cd /d "%~dp0"

:: ---- Step 1: Install Dependencies ----
echo [1/4] Installing Python dependencies...
echo.
pip install -r requirements.txt
if %ERRORLEVEL% neq 0 (
    echo.
    echo ERROR: Failed to install dependencies.
    echo Make sure Python and pip are installed and on your PATH.
    pause
    exit /b 1
)
echo.
echo      Dependencies installed successfully.
echo.

:: ---- Step 2: Clean Previous Build ----
echo [2/4] Cleaning previous build artifacts...
if exist "dist\ClipZ.exe" del /f "dist\ClipZ.exe"
if exist "build" rmdir /s /q "build"
echo      Done.
echo.

:: ---- Step 3: Build with PyInstaller ----
echo [3/4] Building ClipZ.exe with PyInstaller...
echo      (This may take a few minutes)
echo.
pyinstaller ClipZ.spec --noconfirm
if %ERRORLEVEL% neq 0 (
    echo.
    echo ERROR: PyInstaller build failed.
    pause
    exit /b 1
)
echo.
echo      Build completed successfully.
echo.

:: ---- Step 4: Create Desktop Shortcut ----
echo [4/4] Creating desktop shortcut...
set "EXE_PATH=%~dp0dist\ClipZ.exe"
set "ICON_PATH=%~dp0logo.ico"
set "DESKTOP=%USERPROFILE%\Desktop"
set "SHORTCUT=%DESKTOP%\ClipZ Video Editor.lnk"

:: Use PowerShell to create the shortcut
powershell -NoProfile -Command ^
  "$ws = New-Object -ComObject WScript.Shell; ^
   $s = $ws.CreateShortcut('%SHORTCUT%'); ^
   $s.TargetPath = '%EXE_PATH%'; ^
   $s.WorkingDirectory = '%~dp0dist'; ^
   $s.IconLocation = '%ICON_PATH%'; ^
   $s.Description = 'ClipZ Video Editor'; ^
   $s.Save()"

if exist "%SHORTCUT%" (
    echo      Desktop shortcut created: %SHORTCUT%
) else (
    echo      WARNING: Could not create desktop shortcut.
    echo      You can manually create one pointing to: %EXE_PATH%
)

echo.
echo ============================================================
echo   BUILD COMPLETE
echo.
echo   Executable : dist\ClipZ.exe
echo   Shortcut   : %SHORTCUT%
echo ============================================================
echo.
pause
