"""
Artificial Vision — Real AV Scan GUI & Viture AR Glasses HUD Compositor
Preserves 100% authentic software functionality for Kickstarter / Indiegogo:
  1. Generates a clean, rebranded AV Scan Splash overlay (using the NEW Chiseled Woven Aperture logo)
  2. Composites real iPad screen recordings (`ios_av_scan_recording.mov`) cleanly onto any 4-corner tracked iPad screen
  3. Composites translucent dark-glass Viture AR Glasses HUD frames over real or WanGP field footage
"""
import argparse
import os
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRAND_LOGO = os.path.join(ROOT, "assets", "brand", "av_logo.png")


def build_viture_splash_overlay(width=1920, height=1080, progress=0.65):
    """Render translucent dark-glass Viture AR HUD splash card featuring the NEW AV logo."""
    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    # Subtle perspective LiDAR floor grid
    grid_col = (216, 191, 124, 38)
    for x in range(0, width + 1, 96):
        draw.line([(x, int(height * 0.52)), (width // 2 + (x - width // 2) * 3, height)], fill=grid_col, width=1)
    for y in np.linspace(height * 0.55, height, 10):
        draw.line([(0, int(y)), (width, int(y))], fill=grid_col, width=1)

    # Centered Apple-Glass splash card
    cw, ch = 720, 460
    x0, y0 = (width - cw) // 2, (height - ch) // 2
    draw.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=24, fill=(11, 11, 16, 215), outline=(186, 161, 100, 200), width=2)

    # Concentric LiDAR rings behind logo (clean clearance above title)
    cx, cy = width // 2, y0 + 126
    for r, a in [(68, 95), (86, 58), (104, 30)]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(216, 191, 124, a), width=2)

    # Paste NEW Chiseled Woven Aperture AV logo
    if os.path.exists(BRAND_LOGO):
        logo = Image.open(BRAND_LOGO).convert("RGBA").resize((126, 126), Image.Resampling.LANCZOS)
        overlay.alpha_composite(logo, (cx - 63, cy - 63))

    # Crisp progress bar
    bw, bh = 460, 8
    bx, by = (width - bw) // 2, y0 + 344
    draw.rounded_rectangle([bx, by, bx + bw, by + bh], radius=4, fill=(255, 255, 255, 45))
    draw.rounded_rectangle([bx, by, bx + int(bw * progress), by + bh], radius=4, fill=(216, 191, 124, 240))

    # "Enter Projects ->" pill button matching real AV Scan GUI
    btn_w, btn_h = 196, 38
    btn_x, btn_y = (width - btn_w) // 2, y0 + 380
    draw.rounded_rectangle([btn_x, btn_y, btn_x + btn_w, btn_y + btn_h], radius=10, fill=(58, 50, 34, 210), outline=(216, 191, 124, 210), width=1)

    # Labels
    try:
        f_title = ImageFont.truetype("segoeuib.ttf", 28)
        f_sub = ImageFont.truetype("consola.ttf", 14)
        f_btn = ImageFont.truetype("consola.ttf", 15)
    except Exception:
        f_title = ImageFont.load_default()
        f_sub = ImageFont.load_default()
        f_btn = ImageFont.load_default()

    draw.text((cx, y0 + 262), "AV SCAN", fill=(252, 251, 248, 255), font=f_title, anchor="mm")
    draw.text((cx, y0 + 294), "UNIFIED SPATIAL CAPTURE  |  POWERED BY AV SLAM", fill=(216, 191, 124, 235), font=f_sub, anchor="mm")
    draw.text((cx, y0 + 322), "Scanning Connected Airy LiDAR, Stereo RGB-D & RTK Sensors...", fill=(208, 204, 194, 215), font=f_sub, anchor="mm")
    draw.text((cx, btn_y + btn_h // 2), "Enter Projects ->", fill=(252, 251, 248, 240), font=f_btn, anchor="mm")
    return overlay


def composite_screen_quad(bg_frame_bgr, screen_frame_bgr, dst_quad_xy, gloss=0.08):
    """Perspective-warp a real AV Scan iPad screen frame onto 4 corners [TL, TR, BR, BL] of bg_frame."""
    sh, sw = screen_frame_bgr.shape[:2]
    src = np.array([[0, 0], [sw - 1, 0], [sw - 1, sh - 1], [0, sh - 1]], dtype=np.float32)
    dst = np.array(dst_quad_xy, dtype=np.float32)
    M = cv2.getPerspectiveTransform(src, dst)
    warped = cv2.warpPerspective(screen_frame_bgr, M, (bg_frame_bgr.shape[1], bg_frame_bgr.shape[0]), flags=cv2.INTER_LANCZOS4)

    mask = np.zeros(bg_frame_bgr.shape[:2], dtype=np.uint8)
    cv2.fillConvexPoly(mask, dst.astype(np.int32), 255)
    mask_f = cv2.GaussianBlur(mask.astype(np.float32) / 255.0, (3, 3), 0)[..., None]

    out = bg_frame_bgr.astype(np.float32) * (1.0 - mask_f) + warped.astype(np.float32) * mask_f
    if gloss > 0:
        # Subtle glass reflection gradient across top-left corner
        h, w = bg_frame_bgr.shape[:2]
        gx = np.linspace(1.0, 0.0, w)[None, :]
        gy = np.linspace(1.0, 0.0, h)[:, None]
        sheen = np.clip((gx + gy - 0.9) * 1.4, 0.0, 1.0)[..., None] * 255.0 * gloss * mask_f
        out = np.clip(out + sheen, 0, 255)
    return out.astype(np.uint8)


def main():
    parser = argparse.ArgumentParser(description="AV Media Studio — Real GUI & Viture AR HUD Compositor")
    parser.add_argument("--export-splash", action="store_true", help="Export rebranded 1080p transparent Viture AV Scan splash overlay PNG")
    args = parser.parse_args()

    if args.export_splash:
        out_p = os.path.join(ROOT, "assets", "gui", "viture_av_scan_splash_newlogo_1080p.png")
        img = build_viture_splash_overlay(1920, 1080, progress=0.72)
        img.save(out_p, "PNG")
        print("Saved rebranded Viture splash HUD:", out_p)


if __name__ == "__main__":
    main()
