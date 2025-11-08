# Build script for File-Fusion
Write-Host "Building File-Fusion..."

# Clean
if (Test-Path "build") { Remove-Item -Path "build" -Recurse -Force }
if (Test-Path "dist") { Remove-Item -Path "dist" -Recurse -Force }

pyinstaller --noconfirm --onefile --windowed main.py --name File-Fusion

if (Test-Path "dist\File-Fusion.exe") {
    Write-Host "Build successful: dist\File-Fusion.exe"
} else {
    Write-Host "Build failed"
}
