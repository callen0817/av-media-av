# Artificial Vision Media Studio — Dell XPS 16 9640 Quickstart Guide

Your **Dell XPS 16 9640 (NVIDIA RTX 40-series + 32 GB RAM)** is an ideal local **WanGP** machine when configured with **Profile 4 (MMGP Low-VRAM offloading) + INT8 quantization + a 48–64 GB Windows Page File**. Zero monthly subscriptions, 100% private local rendering.

---

## Step 0 · One-Time Safety Setting on the XPS 9640 (2 minutes)
Before running Wan 2.2 14B / S2V on 32 GB RAM + 6–8 GB VRAM, increase Windows Virtual Memory so MMGP model offloading never crashes out of memory:
1. Open **Settings → System → About → Advanced system settings → Performance (Settings) → Advanced → Virtual memory (Change)**.
2. Uncheck *"Automatically manage paging file size"*, pick your NVMe SSD (`C:`), select **Custom size**:
   - **Initial size**: `32768` MB (32 GB)
   - **Maximum size**: `65536` MB (64 GB)
3. Click **Set → OK → Reboot**.

---

## Step 1 · Sync & Drop Your 4 Founder Photos
Because `AV_iOS\av_media_studio\` is inside OneDrive (or copy the whole `av_media_studio\` folder over to your XPS 9640):
Save your 4 photos into `av_media_studio\assets\founder\`:
- `founder_studio_front.jpg` ← **Your studio black-blazer headshot on pure black** (primary reference for S2V & office keyframes!)
- `founder_3q.jpg` ← MALI museum 3/4 portrait
- `founder_front_casual.jpg` ← Cap front portrait
- `founder_profile.jpg` ← Side profile portrait

*(Your voice sample `Cairo_Voice_Sample.m4a`, new Chiseled Woven Aperture logo, real product photos, real 90.5s iPad AV Scan recording, and rebranded 1080p Viture splash HUD are already staged inside `av_media_studio\assets\`!)*

---

## Step 2 · Run the 1-Click Installer on Your XPS 9640
Open **PowerShell** on the Dell XPS 16 9640 and run:
```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\av_media_studio\wangp_pack\install_xps9640.ps1
```
This verifies your RTX GPU, installs FFmpeg, clones `deepbeepmeep/WanGP`, installs PyTorch CUDA + WanGP requirements + **Chatterbox TTS**, and creates two double-click `.bat` launchers inside `av_media_studio\wangp_pack\`.

---

## Step 3 · Generate All 7 Founder Narration Tracks (in Your Real Voice)
Double-click:
```text
av_media_studio\wangp_pack\run_voiceovers_xps9640.bat
```
It cleans a 16-second reference clip from `assets\voice\Cairo_Voice_Sample.m4a` and synthesizes all 7 campaign narration WAVs (`vo_01_brand_reveal.wav` → `vo_07_closing_cta.wav`) into `av_media_studio\exports\voiceovers\`.  
*(Tip: If you ever prefer recording the live founder intro lines directly on your mic, just drop your recording in as `vo_02_founder_intro_a.wav` with the exact same filename!)*

---

## Step 4 · Launch WanGP & Render Your Keyframes + Clips
Double-click:
```text
av_media_studio\wangp_pack\launch_wangp_xps9640.bat
```
Open `http://127.0.0.1:7860` in your browser and confirm **Configuration**:
- **Memory Profile**: `Profile 4 (LowRAM_LowVRAM)`
- **Transformer Quantization**: `int8`
- **Attention**: `SageAttention 2` (or `SDPA` if Sage isn't built)
- **TeaCache**: `1.5x` for fast test runs (`Off` for final masters)

### 4A. Generate the 5 Product-Accurate Keyframes (Zero Quota Limits!)
In WanGP's **Image / Edit** tab (**Qwen-Image-Edit** or **FLUX.1-Kontext**), use the exact reference inputs and prompts in `wangp_pack\wangp_xps9640_presets.json` (`keyframe_generation_in_wangp`) and save outputs to `av_media_studio\keyframes\`:
1. `kf01_founder_office.png` (using your `founder_studio_front.jpg` black-blazer portrait!)
2. `kf02_pedestal_hero.png`
3. `kf03_travertine_unbox_table.png`
4. `kf04_postmodern_scanar_m.png`
5. `kf05_postmodern_scanar_ar_operator.png`

### 4B. Render the Video Shots (Wan 2.2 S2V & I2V)
Use the exact presets in `wangp_pack\wangp_xps9640_presets.json` (`wangp_video_shots`):
- **Founder talking shots (`S02A`, `S02B`, `S07`)**: Select **`Wan 2.2 S2V (Speech-to-Video)`**, load `kf01_founder_office.png` + the corresponding `exports/voiceovers/vo_*.wav`, resolution `832×480` (enable built-in 2× upscaler or upscale to 1080p in Kdenlive/FFmpeg).
- **Product & field shots (`S03`–`S06`)**: Select **`Wan 2.2 I2V 14B`** (or `Wan 2.2 5B` for ultra-fast previews), load each keyframe, `832×480`, `81 frames` (~5s per shot), `25 steps`.

---

## Step 5 · Composite Real AV Scan GUI & Assemble Final Cut
1. **scanAR m iPad Intercuts**: Intercut `S04A` & `S05` directly with authentic full-screen + screen-tracked clips from `assets\gui\ios_av_scan_recording.mov` (trim around the brief orange `"Low texture"` toast banner near the 30%–60% mark so every frame looks spotless!).
2. **scanAR Viture AR Glasses HUD**: Overlay `assets\gui\viture_av_scan_splash_newlogo_1080p.png` (boot sequence) and your desktop/Viture live viewport screenshot cleanly over the postmodern home POV footage using `scripts\composite_real_gui.py` or **Kdenlive** (`Screen` / `Add` blend mode at ~85% opacity for authentic optical see-through AR glass!).
3. **Final Cut (Kdenlive — Free & Open Source)**: Follow the exact 2:30 timing sheet in `scripts\kickstarter_master_storyboard.md`, add subtle obsidian/gold lower-thirds + your new **Chiseled Woven Aperture** intro/outro, and export 1080p H.264 for Kickstarter & Indiegogo!
