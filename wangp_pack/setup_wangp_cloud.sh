#!/usr/bin/env bash
# ==============================================================================
# Artificial Vision — 1-Command Cloud GPU WanGP + Chatterbox Studio Setup
# Target: RunPod / Vast.ai Ubuntu + NVIDIA RTX 4090 (24GB) or A100 (40/80GB)
# Zero monthly subscription — rent only while rendering (~$0.40-$0.70/hr)
# ==============================================================================
set -euo pipefail

WORK_DIR="/workspace/av_studio"
mkdir -p "$WORK_DIR" && cd "$WORK_DIR"

echo "[1/4] Installing system dependencies (ffmpeg, git-lfs)..."
apt-get update -qq && apt-get install -y -qq ffmpeg git-lfs libsndfile1 > /dev/null

echo "[2/4] Cloning WanGP (deepbeepmeep/WanGP)..."
if [ ! -d "$WORK_DIR/WanGP" ]; then
  git clone https://github.com/deepbeepmeep/WanGP.git "$WORK_DIR/WanGP"
fi

echo "[3/4] Setting up Python 3.11 venv + PyTorch CUDA + WanGP requirements..."
python3 -m venv "$WORK_DIR/venv"
source "$WORK_DIR/venv/bin/activate"
pip install --upgrade pip -q
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu124
pip install -r "$WORK_DIR/WanGP/requirements.txt"

echo "[4/4] Installing Chatterbox TTS (open-source founder voice cloning)..."
pip install chatterbox-tts -q || echo "Chatterbox optional install skipped; can install manually."

cat << 'EOF'

================================================================================
AV MEDIA STUDIO READY!
1. Upload your `av_media_studio/keyframes/` and `av_media_studio/assets/voice/` to:
     /workspace/av_studio/inputs/
2. Launch WanGP Web UI (with public Gradio share link for your laptop browser):
     source /workspace/av_studio/venv/bin/activate
     cd /workspace/av_studio/WanGP
     python wgp.py --listen --server-port 7860 --share
3. Recommended WanGP Models for AV Campaign:
   - Founder Talking Shots:  Wan 2.2 S2V (Speech-to-Video) + kf05_founder_office.png
   - Product & Field Shots:  Wan 2.2 I2V 14B (Start/End Keyframe mode, 720p, 24fps)
   - Scenery / Cleanup:      Wan VACE 14B
================================================================================
EOF
