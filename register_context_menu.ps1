# Register File-Fusion in Windows Context Menu
# Run this script as Administrator

Write-Host "===========================================" -ForegroundColor Cyan
Write-Host " File-Fusion - Context Menu Registration  " -ForegroundColor Cyan
Write-Host "===========================================" -ForegroundColor Cyan
Write-Host ""

# Check if running as Administrator
$isAdmin = ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)

if (-not $isAdmin) {
    Write-Host "ERROR: This script must be run as Administrator!" -ForegroundColor Red
    Write-Host "Right-click this script and select 'Run as Administrator'" -ForegroundColor Yellow
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit 1
}

# Get the current directory and Python executable
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$mainPyPath = Join-Path $scriptDir "main.py"
$pythonExe = "D:\Pyfile\.venv\Scripts\pythonw.exe"  # Use pythonw.exe to avoid console window

# Verify files exist
if (-not (Test-Path $mainPyPath)) {
    Write-Host "ERROR: main.py not found at: $mainPyPath" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

if (-not (Test-Path $pythonExe)) {
    Write-Host "ERROR: Python executable not found at: $pythonExe" -ForegroundColor Red
    Write-Host "Please update the pythonExe variable in this script" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "Found main.py: $mainPyPath" -ForegroundColor Green
Write-Host "Found Python: $pythonExe" -ForegroundColor Green
Write-Host ""

# File extensions to register
$extensions = @(
    "png", "jpg", "jpeg", "webp",  # Images
    "pdf",                          # PDFs
    "docx", "pptx"                  # Office files
)

Write-Host "Registering File-Fusion for the following file types:" -ForegroundColor Yellow
$extensions | ForEach-Object { Write-Host "  - .$_" }
Write-Host ""

try {
    foreach ($ext in $extensions) {
        $regPath = "Registry::HKEY_CLASSES_ROOT\.$ext\shell\FileFusion"
        
        # Create main key
        New-Item -Path $regPath -Force | Out-Null
        Set-ItemProperty -Path $regPath -Name "(Default)" -Value "Open with File-Fusion"
        Set-ItemProperty -Path $regPath -Name "Icon" -Value $pythonExe
        
        # Create command subkey
        $commandPath = "$regPath\command"
        New-Item -Path $commandPath -Force | Out-Null
        $commandValue = "`"$pythonExe`" `"$mainPyPath`" `"%1`""
        Set-ItemProperty -Path $commandPath -Name "(Default)" -Value $commandValue
        
        Write-Host "  ✓ Registered .$ext" -ForegroundColor Green
    }
    
    Write-Host ""
    Write-Host "===========================================" -ForegroundColor Green
    Write-Host " SUCCESS! Context menu registered!        " -ForegroundColor Green
    Write-Host "===========================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Now you can:" -ForegroundColor Cyan
    Write-Host "  1. Right-click any supported file" -ForegroundColor White
    Write-Host "  2. Select 'Open with File-Fusion'" -ForegroundColor White
    Write-Host "  3. File-Fusion will open with your file loaded" -ForegroundColor White
    Write-Host ""
    
} catch {
    Write-Host ""
    Write-Host "ERROR: Failed to register context menu" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
    Write-Host ""
}

Read-Host "Press Enter to exit"
