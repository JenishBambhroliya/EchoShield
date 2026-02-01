import os
import sys
import uvicorn
import shutil
import pathlib

def main():
    # 1. Setup FFmpeg Path
    # Look for ffmpeg in user directory if not in PATH
    cwd = pathlib.Path.cwd()
    
    # Try to find ffmpeg manually if not in path
    if not shutil.which("ffmpeg"):
        print("FFmpeg not found in PATH. Searching locally...")
        # Search in standard winget location or local folder
        local_app_data = os.environ.get("LOCALAPPDATA", "")
        search_paths = [
            cwd,
            pathlib.Path(local_app_data) / "Microsoft" / "WinGet" / "Packages"
        ]
        
        ffmpeg_bin = None
        for base in search_paths:
            found = list(base.rglob("ffmpeg.exe"))
            if found:
                ffmpeg_bin = found[0].parent
                break
        
        if ffmpeg_bin:
            print(f"Adding to PATH: {ffmpeg_bin}")
            os.environ["PATH"] = str(ffmpeg_bin) + os.pathsep + os.environ["PATH"]
        else:
            print("WARNING: FFmpeg not found. Audio processing will fail.")
    else:
        print("FFmpeg found in PATH.")

    # 2. Run Uvicorn
    print("Starting Server...")
    sys.path.insert(0, str(cwd))
    
    # Run programmatically
    uvicorn.run("app.main:app", host="0.0.0.0", port=8001, reload=False)

if __name__ == "__main__":
    main()
