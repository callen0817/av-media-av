<#
.SYNOPSIS
  Artificial Vision — Dell XPS 16 9640 Turnkey AI Video Studio Installer
  Tuned specifically for NVIDIA RTX 4050/4060/4070 Laptop GPU (6-8 GB VRAM) + 32 GB System RAM.

  Installs:
    1. FFmpeg (if missing, via winget)
    2. WanGP (deepbeepmeep/WanGP) with CUDA PyTorch + MMGP Profile 4 (Low-VRAM / 32GB-RAM)
    3. Chatterbox TTS (open-source founder voice cloning from Cairo_Voice_Sample.m4a)
    4. One-click launchers:
         - launch_wangp_xps9640.bat   (starts WanGP tuned for 6-8 GB VRAM + 32 GB RAM)
         - run_voiceovers_xps9640.bat (generates all 7 campaign narration WAVs in your voice)
#>
$ErrorActionPreference = "Stop"

$StudioInstall = "C:\AV_WanGP_Studio"
$MediaRepo     = Split-Path -Parent $PSScriptRoot

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "  ARTIFICIAL VISION — DELL XPS 9640 STUDIO INSTALLER" -ForegroundColor Yellow
Write-Host "============================================================" -ForegroundColor Cyan

# 1. Verify NVIDIA GPU & VRAM
$smi = Get-Command nvidia-smi -ErrorAction SilentlyContinue
if (-not $smi) {
    Write-Error "nvidia-smi not found! Run this script on your Dell XPS 16 9640 (with NVIDIA drivers installed), not the Surface Laptop 6."
    exit 1
}
$gpuInfo = & nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv,noheader
Write-Host "[OK] Detected GPU: $gpuInfo" -ForegroundColor Green

# Check Windows Page File (critical for 32 GB RAM offloading with Wan 2.2 14B / S2V!)
$pf = Get-CimInstance Win32_PageFileUsage -ErrorAction SilentlyContinue
if ($pf) {
    $allocGB = [math]::Round(($pf | Measure-Object AllocatedBaseSize -Sum).Sum / 1024, 1)
    Write-Host "[INFO] Current Windows Page File: ${allocGB} GB" -ForegroundColor Cyan
    if ($allocGB -lt 32) {
        Write-Warning "Recommended Page File for 32 GB RAM + Wan 2.2 offloading is 32-64 GB on NVMe SSD."
        Write-Host "  -> Settings > System > About > Advanced system settings > Performance > Virtual Memory" -ForegroundColor Yellow
    }
}

# 2. Ensure FFmpeg & Git are available
if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Host "[1/5] Installing Git via winget..." -ForegroundColor Cyan
    winget install --id Git.Git -e --source winget --accept-source-agreements --accept-package-agreements
}
if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    Write-Host "[1/5] Installing FFmpeg via winget..." -ForegroundColor Cyan
    winget install --id Gyan.FFmpeg -e --source winget --accept-source-agreements --accept-package-agreements
}

# 3. Clone WanGP
New-Item -ItemType Directory -Force -Path $StudioInstall | Out-Null
Set-Location $StudioInstall

if (-not (Test-Path "$StudioInstall\WanGP")) {
    Write-Host "[2/5] Cloning deepbeepmeep/WanGP..." -ForegroundColor Cyan
    git clone https://github.com/deepbeepmeep/WanGP.git "$StudioInstall\WanGP"
} else {
    Write-Host "[2/5] Updating existing WanGP repository..." -ForegroundColor Cyan
    Push-Location "$StudioInstall\WanGP"
    git pull
    Pop-Location
}

# 4. Create isolated Python 3.11 venv + CUDA PyTorch + WanGP deps + Chatterbox
Set-Location "$StudioInstall\WanGP"
if (-not (Test-Path "$StudioInstall\venv\Scripts\python.exe")) {
    Write-Host "[3/5] Creating Python virtual environment..." -ForegroundColor Cyan
    python -m venv "$StudioInstall\venv"
}

$Py  = "$StudioInstall\venv\Scripts\python.exe"
$Pip = "$StudioInstall\venv\Scripts\pip.exe"

Write-Host "[4/5] Installing PyTorch CUDA + WanGP requirements + Chatterbox TTS..." -ForegroundColor Cyan
& $Py -m pip install --upgrade pip
& $Pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu124
& $Pip install -r "$StudioInstall\WanGP\requirements.txt"
& $Pip install chatterbox-tts soundfile opencv-python pillow

# 5. Create 1-Click XPS 9640 Optimized Launchers
Write-Host "[5/5] Creating XPS 9640 launchers..." -ForegroundColor Cyan

$LaunchWanGP = @"
@echo off
title Artificial Vision — WanGP Studio (XPS 9640 RTX Profile 4)
cd /d "$StudioInstall\WanGP"
call "$StudioInstall\venv\Scripts\activate.bat"
echo Launching WanGP optimized for RTX 40-series 6-8GB VRAM + 32GB RAM...
echo Tip: In WanGP UI -> Configuration -> select Profile 4 (LowRAM/LowVRAM) + INT8 quantization + TeaCache!
python wgp.py --profile 4 --listen
pause
"@
Set-Content -Path "$MediaRepo\wangp_pack\launch_wangp_xps9640.bat" -Value $LaunchWanGP -Encoding ASCII

$RunVoiceovers = @"
@echo off
title Artificial Vision — Chatterbox Founder Voiceover Generator
call "$StudioInstall\venv\Scripts\activate.bat"
python "$MediaRepo\scripts\generate_founder_voiceovers.py"
pause
"@
Set-Content -Path "$MediaRepo\wangp_pack\run_voiceovers_xps9640.bat" -Value $RunVoiceovers -Encoding ASCII

Write-Host "`n============================================================" -ForegroundColor Green
Write-Host "  INSTALL COMPLETE! NEXT STEPS ON YOUR DELL XPS 16 9640:" -ForegroundColor Green
Write-Host "  1. Drop your 4 founder photos into: $MediaRepo\assets\founder\" -ForegroundColor White
Write-Host "  2. Run: $MediaRepo\wangp_pack\run_voiceovers_xps9640.bat" -ForegroundColor White
Write-Host "  3. Run: $MediaRepo\wangp_pack\launch_wangp_xps9640.bat" -ForegroundColor White
Write-Host "  4. Follow: $MediaRepo\README_XPS9640_QUICKSTART.md" -ForegroundColor White
Write-Host "============================================================" -ForegroundColor Green
