"""
Artificial Vision — Local Founder Voiceover Generator (Chatterbox TTS)
Uses your authentic recorded voice (`assets/voice/Cairo_Voice_Sample.m4a`) to generate
all 7 cleanly paced Kickstarter & Indiegogo narration tracks locally on your Dell XPS 9640 RTX GPU.
Outputs ready-to-use 24kHz WAV clips for WanGP `Wan 2.2 S2V` (Speech-to-Video) & video editing.
"""
import os
import subprocess
import sys
import wave

STUDIO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_VOICE   = os.path.join(STUDIO_ROOT, "assets", "voice", "Cairo_Voice_Sample.m4a")
REF_WAV     = os.path.join(STUDIO_ROOT, "assets", "voice", "founder_voice_ref_15s.wav")
OUT_DIR     = os.path.join(STUDIO_ROOT, "exports", "voiceovers")
os.makedirs(OUT_DIR, exist_ok=True)

# Master 2:30 Kickstarter + Indiegogo Script (matched to your calm, authoritative cadence)
SCENES = [
    (
        "vo_01_brand_reveal",
        "The physical world moves in three dimensions—yet capturing it has always been slow, bulky, and locked behind fifty-thousand-dollar rigs.",
    ),
    (
        "vo_02_founder_intro_a",
        "I'm the founder of Artificial Vision. We built AV SLAM from the ground up—a unified, sensor-agnostic spatial capture engine.",
    ),
    (
        "vo_02_founder_intro_b",
        "It fuses real-time LiDAR, stereo vision, and IMU data into survey-grade three-D point clouds on the devices you already carry, or completely hands-free in augmented reality.",
    ),
    (
        "vo_03_product_ecosystem",
        "Meet the Artificial Vision ecosystem. AV scanAR: our flagship hands-free scanner for hardhat, backpack, or drone. AV scanHUB: pocket-sized Linux compute built for your belt. And AV scanAR m: instant three-sixty LiDAR capture clamped straight to your iPhone or iPad.",
    ),
    (
        "vo_04_scanar_m_setup",
        "Getting started with scanAR m takes seconds. Open the weatherproof case, clamp the Airy dome onto your iPad or iPhone, plug the DC-to-USB cable straight into a single two-hundred-watt power bank, tap Start Scan, and watch your space materialize in real time.",
    ),
    (
        "vo_05_scanar_m_field",
        "With scanAR m, there's no headset required. Walk naturally while AV Scan fuses three-sixty LiDAR and live RGB directly on your screen—giving you instant floor plan radar, quality telemetry, and one-tap PLY and E57 export.",
    ),
    (
        "vo_06_scanar_scanhub_ar",
        "Need full hands-free endurance? Clip scanHUB to your belt, connect your scanAR hardhat or backpack rig, and power both the Airy LiDAR and Linux compute from the same two-hundred-watt bank. Put on your Viture AR glasses—the AV Scan HUD boots right in your field of view so you verify every millimeter hands-free.",
    ),
    (
        "vo_07_closing_cta",
        "Verify. Direct. Clarify. Back Artificial Vision today on Kickstarter and Indiegogo—and help bring open, precision spatial capture to everyone.",
    ),
]


def prepare_reference_wav():
    """Extract a clean, studio-level 16-second reference clip (0:04 to 0:20) for voice cloning."""
    if not os.path.exists(RAW_VOICE):
        raise FileNotFoundError(f"Missing voice sample: {RAW_VOICE}")
    cmd = [
        "ffmpeg", "-y",
        "-ss", "00:00:02", "-t", "16",
        "-i", RAW_VOICE,
        "-ac", "1", "-ar", "24000",
        "-af", "highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11",
        REF_WAV,
    ]
    print("Preparing clean 16s 24kHz voice reference via ffmpeg...")
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
    print(f"[OK] Reference WAV ready: {REF_WAV}")


def wav_duration_sec(path):
    with wave.open(path, "rb") as wf:
        return wf.getnframes() / float(wf.getframerate())


def main():
    prepare_reference_wav()

    import torch
    import torchaudio
    from chatterbox.tts import ChatterboxTTS

    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Loading Chatterbox TTS on {device}...")
    model = ChatterboxTTS.from_pretrained(device=device)

    print("\nSynthesizing Kickstarter & Indiegogo founder narration tracks:\n")
    for clip_id, text in SCENES:
        out_path = os.path.join(OUT_DIR, f"{clip_id}.wav")
        wav = model.generate(
            text,
            audio_prompt_path=REF_WAV,
            exaggeration=0.42,   # Natural, grounded executive delivery
            cfg_weight=0.55,
        )
        torchaudio.save(out_path, wav.cpu(), model.sr)
        dur = wav_duration_sec(out_path)
        s2v_frames = int(round(dur * 16))  # Wan 2.2 S2V native 16fps grid
        print(f"  [OK] {clip_id}.wav  |  {dur:5.2f}s  |  ~{s2v_frames} Wan frames")

    print(f"\nAll founder voiceovers exported to: {OUT_DIR}")
    print("Feed vo_02_founder_intro_a.wav, vo_02_founder_intro_b.wav, and vo_07_closing_cta.wav directly into WanGP -> Wan 2.2 S2V!")


if __name__ == "__main__":
    main()
