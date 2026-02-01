$ErrorActionPreference = "Stop"

# 1. Setup FFmpeg Path
try {
    $ffmpegVersion = ffmpeg -version 2>&1 | Select-Object -First 1
    Write-Host "FFmpeg found in global PATH: $ffmpegVersion"
}
catch {
    Write-Warning "FFmpeg not found in global PATH. Searching locally..."
    $localAppData = [System.Environment]::GetFolderPath("LocalApplicationData")
    $searchPath = Join-Path $localAppData "Microsoft\WinGet\Packages"
    
    $ffmpegExe = Get-ChildItem -Path $searchPath -Recurse -Filter "ffmpeg.exe" -ErrorAction SilentlyContinue | Select-Object -First 1
    
    if ($ffmpegExe) {
        $binDir = $ffmpegExe.DirectoryName
        $env:PATH = "$binDir;$env:PATH"
        Write-Host "Added to PATH: $binDir"
        ffmpeg -version | Select-Object -First 1
    }
    else {
        Write-Error "Could not locate ffmpeg.exe. Please install it or restart terminal."
    }
}

# 2. Start Uvicorn Server
Write-Host "Starting API Server on http://0.0.0.0:8000"
Write-Host "Press Ctrl+C to stop."
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
