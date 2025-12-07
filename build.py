import PyInstaller.__main__
import os

def build_exe():
    script_name = "timer.py"
    exe_name = "Timer"

    print(f"--- Starting Build for {exe_name} ---")

    args = [
        script_name,
        '--onefile',
        '--noconsole',
        f'--name={exe_name}',
        '--collect-all=customtkinter',
        '--hidden-import=keyboard',   # Explicitly tell PyInstaller to include keyboard
        '--clean',
        '--log-level=WARN'
    ]

    PyInstaller.__main__.run(args)
    print(f"\nBuild Complete! Check the 'dist' folder.")

if __name__ == "__main__":
    build_exe()