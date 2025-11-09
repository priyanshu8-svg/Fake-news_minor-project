# PowerShell script to install CLIP without Git
# Alternative installation method for Windows

Write-Host "CLIP Installation Alternative (Without Git)" -ForegroundColor Green
Write-Host "===========================================" -ForegroundColor Green
Write-Host ""

# Check if requests module is available
try {
    $response = Invoke-WebRequest -Uri "https://api.github.com/repos/openai/CLIP/zipball/main" -UseBasicParsing
    Write-Host "✓ Successfully connected to GitHub" -ForegroundColor Green
} catch {
    Write-Host "✗ Could not connect to GitHub. Please check your internet connection." -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Option 1: Download and install manually" -ForegroundColor Yellow
Write-Host "1. Download CLIP from: https://github.com/openai/CLIP/archive/refs/heads/main.zip"
Write-Host "2. Extract the ZIP file"
Write-Host "3. Open PowerShell in the extracted folder"
Write-Host "4. Run: pip install -e ."
Write-Host ""

Write-Host "Option 2: Install Git for Windows (Recommended)" -ForegroundColor Yellow
Write-Host "1. Download from: https://git-scm.com/download/win"
Write-Host "2. Install with default settings"
Write-Host "3. Restart PowerShell"
Write-Host "4. Run: pip install git+https://github.com/openai/CLIP.git"
Write-Host ""

Write-Host "Option 3: Use the API without CLIP" -ForegroundColor Yellow
Write-Host "The API works fine without CLIP! It will use a fallback method."
Write-Host "Just run: pip install -r requirements.txt"
Write-Host ""

Write-Host "Note: The API is fully functional without CLIP." -ForegroundColor Cyan
Write-Host "CLIP only improves image-text consistency checking." -ForegroundColor Cyan

