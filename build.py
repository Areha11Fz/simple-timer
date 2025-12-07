import PyInstaller.__main__
import os
import shutil

def build_exe():
    # Name of your main Python script
    script_name = "timer.py"
    
    # Name you want for the executable
    exe_name = "Timer"

    print(f"--- Starting Build for {exe_name} ---")

    # Arguments for PyInstaller
    # These match the command line flags exactly
    args = [
        script_name,                        # The script to convert
        '--onefile',                        # Create a single .exe file
        '--noconsole',                      # Don't show the black command window
        f'--name={exe_name}',               # Name of the output file
        '--collect-all=customtkinter',      # Collect CustomTkinter themes/fonts
        '--clean',                          # Clean PyInstaller cache before building
        '--log-level=WARN'                  # Reduce noise in the console
    ]

    # Run PyInstaller
    PyInstaller.__main__.run(args)

    print("\n" + "="*30)
    print(f"Build Complete!")
    print(f"You can find your file here: {os.path.join(os.getcwd(), 'dist', exe_name + '.exe')}")
    print("="*30)

if __name__ == "__main__":
    # Ensure PyInstaller is installed before running
    try:
        import PyInstaller
        build_exe()
    except ImportError:
        print("Error: PyInstaller is not installed.")
        print("Please run: pip install pyinstaller")