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
        Write-Error "Could not locate ffmpeg.exe anywhere. Please restart your terminal."
    }
}

# 2. Start Uvicorn Server in background
Write-Host "Starting API Server..."
# Using Start-Process to detach
$serverProcess = Start-Process -FilePath "python" -ArgumentList "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000" -RedirectStandardOutput "server.log" -RedirectStandardError "server.err" -PassThru -NoNewWindow
if (-not $serverProcess) {
    Write-Error "Failed to start server process."
}

# 3. Wait for startup
Write-Host "Waiting 15 seconds for server to start..."
Start-Sleep -Seconds 15

try {
    # 4. Check if server is up
    $response = Invoke-WebRequest -Uri "http://localhost:8000/health" -Method Get -ErrorAction SilentlyContinue
    if ($response.StatusCode -eq 200) {
        Write-Host "Server is up and running."
    }
    else {
        Write-Warning "Server health check failed. Tests may fail."
    }

    # 5. Run Tests
    Write-Host "Running Tests..."
    python tests/judge_suite.py
}
catch {
    Write-Error "Test execution failed: $_"
}
finally {
    # 6. Cleanup
    Write-Host "Stopping Server..."
    if ($serverProcess) {
        Stop-Process -Id $serverProcess.Id -Force
        Write-Host "Server stopped."
    }
}
