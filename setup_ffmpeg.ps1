$ErrorActionPreference = "Stop"
$ffmpegUrl = "https://www.gyan.dev/ffmpeg/builds/ffmpeg-release-essentials.zip"
$outputZip = "ffmpeg.zip"
$extractPath = "ffmpeg_portable"

Write-Host "Downloading FFmpeg from $ffmpegUrl..."
Invoke-WebRequest -Uri $ffmpegUrl -OutFile $outputZip

Write-Host "Extracting FFmpeg..."
Expand-Archive -Path $outputZip -DestinationPath $extractPath -Force

# Find the bin directory
$binPath = Get-ChildItem -Path $extractPath -Recurse -Filter "ffmpeg.exe" | Select-Object -ExpandProperty DirectoryName -First 1

if ($binPath) {
    Write-Host "FFmpeg found at: $binPath"
    
    # Create a wrapper script to run tests with this path
    $run_content = @"
`$env:PATH = "$binPath;`$env:PATH"
Write-Host "Added $binPath to PATH"
ffmpeg -version
python tests/judge_suite.py
"@
    Set-Content -Path "run_tests_with_ffmpeg.ps1" -Value $run_content
    Write-Host "Created run_tests_with_ffmpeg.ps1"
}
else {
    Write-Error "Could not find ffmpeg.exe in extracted files."
}

# Cleanup zip
Remove-Item $outputZip
