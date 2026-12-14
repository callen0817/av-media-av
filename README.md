# Artificial Vision — AV Media Studio (`av-media-av`)

In-house, zero-subscription AI & real-GUI video production pipeline for **Artificial Vision** (**AV SLAM**, **AV scanAR**, **AV scanAR m**, **AV scanHUB**, and **AV Scan**), engineered for local execution on the **Dell XPS 16 9640 (NVIDIA RTX 40-series + 32 GB RAM)** using **WanGP (`Wan 2.2 S2V` + `Wan 2.2 I2V` + `Qwen-Image-Edit / FLUX Kontext`)** and **Chatterbox TTS**.

---

## Quick Setup on Dell XPS 16 9640

### 1. Clone (with Git LFS for full-resolution iPad screen recording)
```powershell
git lfs install
git clone https://github.com/callen0817/av-media-av.git
cd av-media-av
```

### 2. One-Time Windows Virtual Memory Safety Check (2 min)
With 32 GB RAM + 6–8 GB VRAM running Wan 2.2 14B via MMGP Profile 4, set your NVMe SSD Page File to **32–64 GB** (`Settings → System → About → Advanced system settings → Performance → Virtual Memory`) and reboot.

### 3. Add Your 4 Founder Photos
Save your 4 founder reference portraits into `assets/founder/`:
- `assets/founder/founder_studio_front.jpg` *(black-blazer studio portrait on pure black — primary face reference for Wan 2.2 S2V & office keyframes)*
- `assets/founder/founder_3q.jpg`
- `assets/founder/founder_front_casual.jpg`
- `assets/founder/founder_profile.jpg`

*(Your voice sample `assets/voice/Cairo_Voice_Sample.m4a`, new Chiseled Woven Aperture brand kit + 3D STLs, real product photos, real 90.5s iPad AV Scan screen recording, and rebranded 1080p Viture AR HUD splash overlay are already included in this repo.)*

### 4. Run the 1-Click Installer
```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\wangp_pack\install_xps9640.ps1
```
This installs FFmpeg, clones `deepbeepmeep/WanGP`, configures CUDA PyTorch + Chatterbox TTS, and creates:
- `wangp_pack\run_voiceovers_xps9640.bat` — synthesizes all 7 Kickstarter/Indiegogo narration WAVs in your voice
- `wangp_pack\launch_wangp_xps9640.bat` — launches WanGP pre-configured for **Profile 4**

### 5. Follow the Full Production Playbook
- **Step-by-step XPS 9640 Guide**: `README_XPS9640_QUICKSTART.md`
- **Master 2:30 Kickstarter + Indiegogo Script & Storyboard**: `scripts/kickstarter_master_storyboard.md`
- **Exact WanGP Keyframe & Video Shot Prompts/Settings**: `wangp_pack/wangp_xps9640_presets.json`
- **Real iPad Screen & Viture AR HUD Compositor**: `scripts/composite_real_gui.py`
- **Cloud RTX 4090 / A100 Fallback Installer** (RunPod / Vast.ai): `wangp_pack/setup_wangp_cloud.sh`

---

## Repository Structure
```text
av-media-av/
├── assets/
│   ├── brand/          # New Chiseled Woven Aperture SVG, iOS AppIcons, splash PNG, B&W, watertight 3D STLs + generator
│   ├── founder/        # Drop your 4 founder portraits here
│   ├── gui/            # Real 90.5s iPad AV Scan recording (Git LFS), clean frames, rebranded 1080p Viture splash HUD
│   ├── products/       # Real scanAR (hardhat/backpack/rig), scanHUB, scanAR m (clamp/iPad/case) photography
│   └── voice/          # Cairo_Voice_Sample.m4a (clean founder voice reference)
├── keyframes/          # Generated 16:9 master keyframes go here
├── scripts/
│   ├── kickstarter_master_storyboard.md
│   ├── generate_founder_voiceovers.py
│   └── composite_real_gui.py
├── wangp_pack/
│   ├── install_xps9640.ps1
│   ├── setup_wangp_cloud.sh
│   └── wangp_xps9640_presets.json
└── exports/            # Generated voiceovers, WanGP renders, final campaign cuts
```
