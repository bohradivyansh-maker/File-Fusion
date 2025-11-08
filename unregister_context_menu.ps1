# Unregister File-Fusion from Windows Context Menu
# Run this script as Administrator if you want to remove the context menu entries

Write-Host "===========================================" -ForegroundColor Cyan
Write-Host " File-Fusion - Context Menu Removal       " -ForegroundColor Cyan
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

# File extensions to unregister
$extensions = @(
    "png", "jpg", "jpeg", "webp",  # Images
    "pdf",                          # PDFs
    "docx", "pptx"                  # Office files
)

Write-Host "Removing File-Fusion context menu entries..." -ForegroundColor Yellow
Write-Host ""

try {
    foreach ($ext in $extensions) {
        $regPath = "Registry::HKEY_CLASSES_ROOT\.$ext\shell\FileFusion"
        
        if (Test-Path $regPath) {
            Remove-Item -Path $regPath -Recurse -Force
            Write-Host "  ✓ Removed .$ext" -ForegroundColor Green
        } else {
            Write-Host "  - No entry for .$ext" -ForegroundColor Gray
        }
    }
    
    Write-Host ""
    Write-Host "===========================================" -ForegroundColor Green
    Write-Host " Context menu entries removed!            " -ForegroundColor Green
    Write-Host "===========================================" -ForegroundColor Green
    Write-Host ""
    
} catch {
    Write-Host ""
    Write-Host "ERROR: Failed to remove context menu entries" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
    Write-Host ""
}

Read-Host "Press Enter to exit"
