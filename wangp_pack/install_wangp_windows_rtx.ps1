<#
.SYNOPSIS
  Artificial Vision — Windows NVIDIA RTX Workstation WanGP Installer
  Run this ONLY on a Windows PC equipped with an NVIDIA RTX GPU (>= 8 GB VRAM; 16-24 GB recommended).
  (Note: Laptops with Intel Arc integrated graphics should use `setup_wangp_cloud.sh` on a cloud RTX GPU.)
#>
$ErrorActionPreference = "Stop"
$StudioRoot = "C:\AV_WanGP_Studio"

Write-Host "Checking for NVIDIA CUDA GPU..." -ForegroundColor Cyan
$smi = Get-Command nvidia-smi -ErrorAction SilentlyContinue
if (-not $smi) {
    Write-Warning "No NVIDIA GPU detected on this machine (nvidia-smi not found)."
    Write-Host "Use av_media_studio\wangp_pack\setup_wangp_cloud.sh on a pay-as-you-go RunPod/Vast.ai RTX 4090 instead!" -ForegroundColor Yellow
    exit 1
}
& nvidia-smi --query-gpu=name,memory.total --format=csv,noheader

New-Item -ItemType Directory -Force -Path $StudioRoot | Out-Null
Set-Location $StudioRoot

if (-not (Test-Path "$StudioRoot\WanGP")) {
    Write-Host "Cloning deepbeepmeep/WanGP..." -ForegroundColor Cyan
    git clone https://github.com/deepbeepmeep/WanGP.git "$StudioRoot\WanGP"
}

Set-Location "$StudioRoot\WanGP"
Write-Host "Running official WanGP Windows installer..." -ForegroundColor Cyan
if (Test-Path "scripts\install.bat") {
    cmd /c scripts\install.bat
} else {
    python -m venv venv
    .\venv\Scripts\pip install --upgrade pip
    .\venv\Scripts\pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu124
    .\venv\Scripts\pip install -r requirements.txt
}

Write-Host "`nDone! Launch WanGP with:" -ForegroundColor Green
Write-Host "  cd $StudioRoot\WanGP && python wgp.py" -ForegroundColor White
