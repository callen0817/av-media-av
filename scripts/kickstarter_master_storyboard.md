# Artificial Vision — Kickstarter & Indiegogo Master Video Production Blueprint
**Studio Directory**: `av_media_studio/`  
**Primary AI Engine**: **WanGP** (`Wan 2.2 S2V` + `Wan 2.2 I2V 14B/5B` + `VACE`) + **Chatterbox TTS** (Founder Voice Clone from `assets/voice/Cairo_Voice_Sample.m4a`) + **OpenCV/FFmpeg Real GUI Compositor**  
**Brand Palette**: Obsidian Dark (`#0B0B10`), Warm Platinum (`#FCFBF8`), Champagne Gold (`#D8BF7C` / `#BAA164`)  
**Brand Mark**: Chiseled Woven Aperture (`assets/brand/av_logo.svg`)

---

## Crowdfunding Platform Compliance Checklist
- **Kickstarter Authentic Prototype Rule**: All hardware operation shots (iPad `AV Scan` live RGB point cloud from `assets/gui/ios_av_scan_recording.mov` and `AV Scan` Linux/Viture HUD telemetry) use **real working software footage** composited cleanly onto devices.
- **AI Disclosure**: Disclose AI-assisted virtual studio staging / presenter cinematography clearly in the Kickstarter *"Use of AI"* section and Indiegogo FAQ while confirming all hardware designs, point clouds, and scanning workflows reflect real working prototypes.

---

## Real Hardware & Wiring Continuity Spec (Enforced Across Every Shot)
| Product | Exact Physical Appearance | Power & Cabling | Display / Interaction |
| :--- | :--- | :--- | :--- |
| **AV scanAR** | RoboSense Airy glossy black 360° dome LiDAR + dual angled stereo cameras + optional dual RTK antennas on **carbon-fiber hardhat** (new AV logo front) or **black backpack mast** | Braided **DC-to-USB-C/USB3 cable** from **UGREEN Nexode 25000mAh 200W** (`B0CXHM5RY2`, vertical charcoal brick w/ TFT wattage screen) powering **BOTH Airy LiDAR and Linux scanHUB** | Operator wears **Viture AR glasses** — live translucent **AV Scan HUD** overlay floats over real scene |
| **AV scanHUB** | Matte-black slatted Linux compute box w/ top cooling fan (new AV logo on hub) + dual gold-SMA antennas + HDMI/USB3/RJ45/USB-C ports | Clips onto operator's **hip belt mount**; powered via USB-C PD from the **UGREEN Nexode 200W** | Headless belt-mounted compute feeding Viture AR glasses + recording SLAM |
| **AV scanAR m** | RoboSense Airy glossy black 360° dome LiDAR in matte-black hexagonal dual-rail clamp w/ thumbscrew, stored in clear polycarbonate waterproof carabiner case w/ black foam | Clamps directly to back of **iPad Air/Pro or iPhone**; braided **DC-to-USB-C cable** plugs into **UGREEN Nexode 200W** power bank on belt | **NO AR glasses** — operator taps & scans directly on the **iPad / iPhone screen** running **AV Scan iOS** |

---

## Master Campaign Trailer (2:30) — Shot-by-Shot Storyboard & WanGP Prompts

### Scene 01 · Brand Reveal (`0:00 – 0:08`)
- **Visual**: 3D point cloud of a postmodern home coalesces into glowing champagne-gold particles and resolves into the **Chiseled Woven Aperture AV logo** (`#FCFBF8` A + `#D8BF7C` V & pupil) on deep `#0B0B10` obsidian.
- **Engine**: Blender / Python particle-to-SVG reveal (zero AI artifacts).
- **Voiceover (Founder)**: *"The physical world moves in three dimensions—yet capturing it has always been slow, bulky, and locked behind fifty-thousand-dollar rigs."*

### Scene 02 · Founder Office Introduction (`0:08 – 0:32`)
- **Keyframe**: `keyframes/kf05_founder_office.png` *(generated once founder photos are added to `assets/founder/`)* — Luxury dark obsidian office with backlit champagne-gold wall strips, warm brass lamp, **founder** seated at desk with `scanAR`, `scanAR m`, `scanHUB`, Viture glasses, and UGREEN Nexode 200W laid out cleanly.
- **WanGP Model**: **`Wan 2.2 S2V (Speech-to-Video)`**
- **Audio Input**: `exports/vo_02_founder_intro.wav` (generated via Chatterbox from `Cairo_Voice_Sample.m4a` or recorded live).
- **WanGP Prompt**:
  > *Medium studio portrait of the founder seated calmly at a dark obsidian executive desk with backlit warm champagne-gold architectural strips and hardware prototypes arranged cleanly in front of him. Natural confident hand gestures, subtle head movement, authentic eye contact with camera, shallow depth of field, 50mm cinema lens, steady tripod framing, zero distortion of hardware on desk.*
- **Voiceover**: *"I'm [Name], founder of Artificial Vision. We built AV SLAM from the ground up—a unified, sensor-agnostic spatial capture engine that turns real-time LiDAR, stereo vision, and IMU data into survey-grade 3D point clouds on the devices you already carry, or hands-free in augmented reality."*

### Scene 03 · Product Family Hero Showcase (`0:32 – 0:55`)
- **Keyframe**: `keyframes/kf01_pedestal_hero.png`
- **WanGP Model**: **`Wan 2.2 I2V 14B`** (or `5B` quantized for fast tests)
- **WanGP Prompt**:
  > *Slow cinematic 12-degree dolly orbit from left to right across matte dark obsidian studio pedestals rim-lit in warm champagne gold. Subtle floating volumetric light mist, crisp specular reflection gliding smoothly across the glossy black hemispherical LiDAR domes on the carbon-fiber hardhat, the slatted fan-cooled compute box, and the iPad-mounted LiDAR clamp. Ultra-stable hardware geometry, Apple keynote product film look, 24fps.*
- **Voiceover**: *"Meet the Artificial Vision ecosystem—powered by AV SLAM. AV scanAR: our flagship hands-free spatial scanner for hardhat, backpack, or drone. AV scanHUB: pocket-sized Linux compute built for your belt. And AV scanAR m: instant 360-degree LiDAR capture clamped straight to your iPhone or iPad."*

### Scene 04 · From Box to Scan — `scanAR m` Setup (`0:55 – 1:20`)
- **Keyframe**: `keyframes/kf02_travertine_unbox_table.png` → cut to close-up mounting + plugging cable into UGREEN Nexode 200W → cut to **real iPad screen (`ios_av_scan_recording.mov`)**.
- **WanGP Model**: **`Wan 2.2 I2V` (Start-End Keyframe mode)** + **Real GUI Compositor (`scripts/composite_real_gui.py`)**
- **Shots**:
  1. `0:55–1:03`: Unlatch clear waterproof `scanAR m` case on the travertine table; slide dual-rail clamp onto the back of the iPad Air and tighten thumbscrew.
  2. `1:03–1:10`: Close-up inserting the braided DC-to-USB-C power cable into the **UGREEN Nexode 25000mAh 200W** power bank; TFT display lights up showing active wattage powering the Airy LiDAR dome.
  3. `1:10–1:20`: Thumb taps **Start Scan** on the iPad screen → seamless cut to real `AV Scan` iOS live recording (`ios_av_scan_recording.mov`, real-time RGB point cloud + 2D floor plan radar).
- **Voiceover**: *"Getting started with scanAR m takes seconds. Open the weatherproof case, clamp the Airy dome onto your iPad or iPhone, plug the DC-to-USB-C cable straight into a single 200-watt power bank, tap Start Scan—and watch your space materialize in real time."*

### Scene 05 · Postmodern Home Demo — `scanAR m` iPad Intercut (`1:20 – 1:42`)
- **Keyframe**: `keyframes/kf03_postmodern_scanar_m_ipad.png`
- **WanGP Model**: **`Wan 2.2 I2V`** (operator walking smoothly along sunlit slate walkway holding iPad + scanAR m, NO AR glasses) **intercut 3× with full-screen & over-shoulder real `ios_av_scan_recording.mov`**!
- **WanGP Prompt**:
  > *Smooth Steadicam tracking shot following behind an operator walking steadily along the sunlit slate walkway of a striking white postmodern home. Operator wears a matte-black jacket, no glasses, holding a space-gray iPad Air with the black hemispherical LiDAR dome clamped to its back and a braided cable tucked neatly to the belt power bank. Golden-hour sunlight, natural motion, zero warping of the tablet or LiDAR mount.*
- **Voiceover**: *"With scanAR m, there's no headset required. Walk naturally while AV Scan fuses 360-degree LiDAR and live RGB directly on your screen—giving you instant coverage radar, quality metrics, and one-tap PLY and E57 export."*

### Scene 06 · From Box to Scan + Field Demo — `scanAR` + `scanHUB` + Viture AR Glasses (`1:42 – 2:15`)
- **Keyframes**:
  - `kf02_travertine_unbox_table.png` (plugging **scanAR** into **scanHUB**, clipping **scanHUB** to hip belt, plugging DC-to-USB3/USB-C cables into **UGREEN Nexode 200W** powering **both Airy and scanHUB**, powering on!)
  - `kf06_postmodern_scanar_operator.png` *(hardhat / backpack operator walking the postmodern home wearing Viture AR glasses)*
  - `kf04_postmodern_scanar_viture_pov.png` *(first-person optical see-through POV through Viture AR glasses with authentic **AV Scan** HUD booting up and scanning live!)*
- **WanGP Model**: **`Wan 2.2 I2V`** + **`scripts/composite_real_gui.py`** (overlays authentic Viture HUD splash → live viewport telemetry → point cloud progression!)
- **Voiceover**: *"Need total hands-free endurance? Clip scanHUB to your belt, connect your scanAR hardhat or backpack rig, and power both the Airy LiDAR and Linux compute from the same 200-watt bank. Put on your Viture AR glasses—the AV Scan HUD boots right in your field of view so you verify every millimeter while keeping both hands free."*

### Scene 07 · Founder Closing & Crowdfunding CTA (`2:15 – 2:30`)
- **Keyframe**: `keyframes/kf05_founder_office.png` (closer framing) → end card with **Chiseled Woven Aperture AV logo** + *"ARTIFICIAL VISION · VERIFY · DIRECT · CLARIFY · Back us on Kickstarter & Indiegogo."*
- **WanGP Model**: **`Wan 2.2 S2V`**
- **Voiceover**: *"Verify. Direct. Clarify. Back Artificial Vision today on Kickstarter and Indiegogo—and help bring open, precision spatial capture to everyone."*

---

## Modular 6-Video Cutdown Plan (Derived From Master Assets)
1. **01 — Introducing Artificial Vision** (Scenes 01 + 02 + 03 + 07)
2. **02 — AV SLAM: The Core Engine** (Scene 01 + live `AV_SLAM` / iPad point-cloud telemetry + C-SLAM lobby UI)
3. **03 — Introducing scanAR + scanHUB** (Scenes 03 + 06 + 07)
4. **04 — Introducing scanAR m** (Scenes 03 + 04 + 05 + 07)
5. **05 — AV Scan: Live Capture Demo** (Full real `ios_av_scan_recording.mov` + Viture AR HUD walkthrough)
6. **06 — From Box to Scan** (Extended Scenes 04 + 06 tabletop assembly & power-on)
