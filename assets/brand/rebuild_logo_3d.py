"""
Artificial Vision (AV) — Official Brand Mark Production Generator
Generates the complete flat-vector brand kit from exact CAD geometry:
  Design: Chiseled Woven Aperture (180-degree symmetric bar-less AV + Solid Eye Pupil)
  Palette:
    - Obsidian Dark:   #0B0B10 (App Icon backdrop)
    - Warm Platinum:   #FCFBF8 (Ribbon A — AppleGlassTheme whiteWarm)
    - Champagne Gold:  #D8BF7C (Ribbon V & Solid Pupil — AppleGlassTheme goldMuted)

Outputs:
  1. av_logo.svg                              (1024x1024 master transparent vector SVG)
  2. ios/AVScan/Assets/av_logo.png            (1024x1024 RGBA transparent splash & HUD mark)
  3. ios/AVScan/Assets/AppIcon1024x1024.png   (1024x1024 RGB Obsidian Dark App Store icon)
  4. ios/AVScan/Assets/AppIcon60x60@2x.png    (120x120 RGB)
  5. ios/AVScan/Assets/AppIcon60x60@3x.png    (180x180 RGB)
  6. ios/AVScan/Assets/AppIcon76x76~ipad.png  (76x76 RGB)
  7. ios/AVScan/Assets/AppIcon76x76@2x~ipad.png (152x152 RGB)
  8. ios/AVScan/Assets/AppIcon83.5x83.5@2x~ipad.png (167x167 RGB)
  9. logo_bw.png                              (1024x1024 L grayscale white-on-black)
 10. logo_3d_centered.stl                     (watertight 88mm wide x 20mm deep centered at origin)
 11. logo_3d.stl                              (watertight 82mm wide x 10mm deep, Z in [0, 10])
"""
import math
import os
import numpy as np
from PIL import Image, ImageDraw
import trimesh
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(ROOT_DIR, "ios", "AVScan", "Assets")
os.makedirs(ASSETS_DIR, exist_ok=True)

# Official Brand Palette (Flat Vector, aligned with AppleGlassTheme.mm)
COL_OBSIDIAN = (11, 11, 16)       # #0B0B10
COL_PLATINUM = (252, 251, 248)    # #FCFBF8
COL_GOLD     = (216, 191, 124)    # #D8BF7C
HEX_PLATINUM = "#FCFBF8"
HEX_GOLD     = "#D8BF7C"

# Locked Master Geometry Constants (1000 x 1000 canonical design space)
STROKE_W   = 58.0
TOP_Y      = 272.0
BOT_Y      = 728.0
A_FOOT_X   = 96.0
A_APEX_X   = 290.0
EYE_BULGE  = 0.45
WEAVE_GAP  = 22.0
PUPIL_R    = 64.0


# ---------------------------------------------------------------------------
# Exact CAD Geometry Construction
# ---------------------------------------------------------------------------
def _sample_line(p0, p1, n=48):
    p0, p1 = np.array(p0, float), np.array(p1, float)
    ts = np.linspace(0.0, 1.0, n)[:, None]
    return p0 + ts * (p1 - p0)


def _sample_arc_toward(p0, p1, bulge_mag, toward_pt, n=320):
    p0a, p1a, ta = np.array(p0, float), np.array(p1, float), np.array(toward_pt, float)
    v = p1a - p0a
    L = float(np.linalg.norm(v))
    mid = 0.5 * (p0a + p1a)
    nrm = np.array([-v[1] / L, v[0] / L])
    sign = 1.0 if float(np.dot(ta - mid, nrm)) >= 0 else -1.0
    s = sign * abs(bulge_mag) * (L * 0.5)
    half = L * 0.5
    R = (s * s + half * half) / (2.0 * abs(s))
    center = mid - sign * (R - abs(s)) * nrm
    a0 = math.atan2(p0a[1] - center[1], p0a[0] - center[0])
    a1 = math.atan2(p1a[1] - center[1], p1a[0] - center[0])
    da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
    ang = np.linspace(a0, a0 + da, n)
    return np.column_stack([center[0] + R * np.cos(ang), center[1] + R * np.sin(ang)])


def _extend_seg(p0, p1, ext_start=0.0, ext_end=0.0):
    p0, p1 = np.array(p0, float), np.array(p1, float)
    d = p1 - p0
    d = d / max(np.linalg.norm(d), 1e-8)
    return (tuple(p0 - d * ext_start), tuple(p1 + d * ext_end))


def build_brand_geometry():
    """Build exact 180-degree symmetric Chiseled Woven Aperture geometry in 1000x1000 space."""
    a_foot = (A_FOOT_X, BOT_Y)
    a_apex = (A_APEX_X, TOP_Y)
    v_vertex = (1000.0 - A_APEX_X, 1000.0 - TOP_Y)

    lower_lid = _sample_arc_toward(a_apex, v_vertex, bulge_mag=EYE_BULGE, toward_pt=(200, 750), n=320)
    a_f_ext, _ = _extend_seg(a_foot, a_apex, 60.0, 0.0)
    chain = np.vstack([_sample_line(a_f_ext, a_apex, 48)[:-1], lower_lid])

    rib_a_full = LineString(chain).buffer(
        STROKE_W * 0.5, quad_segs=64, cap_style=2, join_style=2, mitre_limit=2.8
    )
    rib_a_full = rib_a_full.intersection(box(0, TOP_Y - STROKE_W * 0.56, 1000, 1000))
    rib_a_full = rib_a_full.buffer(4.0, quad_segs=40).buffer(-4.0, quad_segs=40)
    rib_a_full = rib_a_full.difference(box(0, BOT_Y, 460, 1000))

    rib_v_full = affinity.rotate(rib_a_full, 180.0, origin=(500.0, 500.0))

    # Concentric laser-cut weave clearance (V over A at bottom-right, A over V at top-left)
    br_zone = box(480, 480, 1000, 1000)
    rib_a = rib_a_full.difference(rib_v_full.buffer(WEAVE_GAP, quad_segs=64).intersection(br_zone))
    polys_a = [p for p in (rib_a.geoms if rib_a.geom_type == "MultiPolygon" else [rib_a]) if p.area > 1500]
    rib_a = unary_union(polys_a)
    rib_v = affinity.rotate(rib_a, 180.0, origin=(500.0, 500.0))

    pupil = Point(500.0, 500.0).buffer(PUPIL_R, resolution=96)
    return rib_a, rib_v, pupil


# ---------------------------------------------------------------------------
# 1. Master Vector SVG Export (1024 x 1024)
# ---------------------------------------------------------------------------
def _geom_to_svg_d(geom, scale=1.024, offset=(0.0, 0.0), tol=0.06, prec=2):
    polys = [geom] if geom.geom_type == "Polygon" else list(geom.geoms)
    parts = []
    ox, oy = offset
    for poly in polys:
        sp = poly.simplify(tol, preserve_topology=True)
        for ring in [sp.exterior] + list(sp.interiors):
            coords = list(ring.coords)[:-1]
            if len(coords) < 3:
                continue
            segs = [f"M {coords[0][0] * scale + ox:.{prec}f} {coords[0][1] * scale + oy:.{prec}f}"]
            for x, y in coords[1:]:
                segs.append(f"L {x * scale + ox:.{prec}f} {y * scale + oy:.{prec}f}")
            segs.append("Z")
            parts.append(" ".join(segs))
    return " ".join(parts)


def export_svg(rib_a, rib_v, out_path):
    s = 1.024
    d_a = _geom_to_svg_d(rib_a, scale=s, tol=0.06, prec=2)
    d_v = _geom_to_svg_d(rib_v, scale=s, tol=0.06, prec=2)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">
  <title>Artificial Vision — Chiseled Woven Aperture Brand Mark</title>
  <g id="av-mark">
    <path id="ribbon-a" d="{d_a}" fill="{HEX_PLATINUM}" fill-rule="evenodd"/>
    <path id="ribbon-v" d="{d_v}" fill="{HEX_GOLD}" fill-rule="evenodd"/>
    <circle id="eye-pupil" cx="512.00" cy="512.00" r="{PUPIL_R * s:.2f}" fill="{HEX_GOLD}"/>
  </g>
</svg>
'''
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"Exported SVG: {out_path} ({os.path.getsize(out_path)} bytes)")


# ---------------------------------------------------------------------------
# 2. 4x-Supersampled Anti-Aliased PNG Renderer (Exact Apple HIG Dimensions)
# ---------------------------------------------------------------------------
def _draw_poly_pil(draw, geom, fill, scale, ox, oy):
    polys = [geom] if geom.geom_type == "Polygon" else list(geom.geoms)
    for poly in polys:
        pts = [(x * scale + ox, y * scale + oy) for x, y in poly.exterior.coords]
        draw.polygon(pts, fill=fill)


def render_supersampled_image(rib_a, rib_v, pupil, target_px, mode="RGB", bg_color=COL_OBSIDIAN,
                              col_a=COL_PLATINUM, col_v=COL_GOLD, fill_ratio=0.90, ss=4):
    """Render razor-sharp supersampled PNG with exact flat brand colors and Lanczos downsampling."""
    hi = target_px * ss
    if mode == "RGBA":
        img = Image.new("RGBA", (hi, hi), (0, 0, 0, 0))
        ca = (*col_a, 255)
        cv = (*col_v, 255)
    elif mode == "L":
        img = Image.new("L", (hi, hi), bg_color)
        ca = col_a
        cv = col_v
    else:
        img = Image.new("RGB", (hi, hi), bg_color)
        ca = col_a
        cv = col_v

    draw = ImageDraw.Draw(img)
    # Map 1000x1000 design space centered into hi x hi canvas with fill_ratio
    scale = (hi / 1000.0) * fill_ratio
    ox = (hi - 1000.0 * scale) * 0.5
    oy = (hi - 1000.0 * scale) * 0.5

    _draw_poly_pil(draw, rib_a, ca, scale, ox, oy)
    _draw_poly_pil(draw, rib_v, cv, scale, ox, oy)
    _draw_poly_pil(draw, pupil, cv, scale, ox, oy)

    if ss > 1:
        img = img.resize((target_px, target_px), Image.Resampling.LANCZOS)
    return img


def export_png_kit(rib_a, rib_v, pupil):
    # Master 1024x1024 iOS App Icon (Obsidian Dark, 88% canvas -> ~77% mark width inside Apple HIG safe zone)
    icon_1024 = render_supersampled_image(
        rib_a, rib_v, pupil, target_px=1024, mode="RGB",
        bg_color=COL_OBSIDIAN, col_a=COL_PLATINUM, col_v=COL_GOLD, fill_ratio=0.88, ss=4
    )
    icon_specs = [
        ("AppIcon1024x1024.png", 1024),
        ("AppIcon60x60@2x.png", 120),
        ("AppIcon60x60@3x.png", 180),
        ("AppIcon76x76~ipad.png", 76),
        ("AppIcon76x76@2x~ipad.png", 152),
        ("AppIcon83.5x83.5@2x~ipad.png", 167),
    ]
    for fname, px in icon_specs:
        out_p = os.path.join(ASSETS_DIR, fname)
        if px == 1024:
            im = icon_1024
        else:
            # Render directly at high supersampling for ultra-sharp small icons
            im = render_supersampled_image(
                rib_a, rib_v, pupil, target_px=px, mode="RGB",
                bg_color=COL_OBSIDIAN, col_a=COL_PLATINUM, col_v=COL_GOLD, fill_ratio=0.88, ss=8
            )
        im.save(out_p, "PNG", optimize=True)
        print(f"Exported iOS Icon: {out_p} ({im.size}, {im.mode})")

    # Transparent 1024x1024 RGBA Splash & HUD Badge Logo (fits cleanly inside concentric LiDAR rings & 36px circle)
    splash_logo = render_supersampled_image(
        rib_a, rib_v, pupil, target_px=1024, mode="RGBA",
        col_a=COL_PLATINUM, col_v=COL_GOLD, fill_ratio=0.96, ss=4
    )
    splash_p = os.path.join(ASSETS_DIR, "av_logo.png")
    splash_logo.save(splash_p, "PNG", optimize=True)
    print(f"Exported Splash Logo: {splash_p} ({splash_logo.size}, {splash_logo.mode})")

    # Monochrome 1024x1024 L grayscale (white logo on pure black — matches existing logo_bw.png)
    bw_logo = render_supersampled_image(
        rib_a, rib_v, pupil, target_px=1024, mode="L",
        bg_color=0, col_a=255, col_v=255, fill_ratio=0.94, ss=4
    )
    bw_p = os.path.join(ROOT_DIR, "logo_bw.png")
    bw_logo.save(bw_p, "PNG", optimize=True)
    print(f"Exported B&W Mark: {bw_p} ({bw_logo.size}, {bw_logo.mode})")


# ---------------------------------------------------------------------------
# 3. Watertight 3D STL Export (Naturally 1-Piece Stencil-Safe — Zero Bridges Needed!)
# ---------------------------------------------------------------------------
def export_3d_stls(rib_a, rib_v, pupil):
    union_2d = unary_union([rib_a, rib_v, pupil])

    # Verify zero floating islands when used as a 100% through back-wall stencil cutter!
    wall_check = box(0, 0, 1000, 1000).difference(union_2d)
    n_wall_pieces = 1 if wall_check.geom_type == "Polygon" else len(list(wall_check.geoms))
    assert n_wall_pieces == 1, f"Expected 1 connected back-wall piece, got {n_wall_pieces}"
    print(f"3D Stencil Check PASSED: back-wall remains {n_wall_pieces} single connected piece (zero floating islands!)")

    minx, miny, maxx, maxy = union_2d.bounds
    poly_w = maxx - minx
    cx = (minx + maxx) * 0.5
    cy = (miny + maxy) * 0.5

    def build_stl(target_width_mm, height_mm, z_offset_mm, out_name):
        scale = target_width_mm / poly_w
        # Flip Y to convert SVG Y-down -> 3D CAD Y-up (right-side up when rotated +90 deg X in Blender)
        centered = affinity.translate(union_2d, xoff=-cx, yoff=-cy)
        scaled = affinity.scale(centered, xfact=scale, yfact=-scale, origin=(0.0, 0.0))
        # Slightly simplify at 0.03mm tolerance for clean watertight CAD triangulation
        scaled = scaled.simplify(0.03, preserve_topology=True)
        geoms = list(scaled.geoms) if hasattr(scaled, "geoms") else [scaled]
        meshes = [trimesh.creation.extrude_polygon(g, height=height_mm) for g in geoms if g.area > 0.2]
        mesh = trimesh.util.concatenate(meshes)
        if z_offset_mm != 0.0:
            mesh.apply_translation([0.0, 0.0, z_offset_mm])
        out_p = os.path.join(ROOT_DIR, out_name)
        mesh.export(out_p)
        print(
            f"Exported 3D STL: {out_p} | extents={[round(v, 2) for v in mesh.extents.tolist()]} mm | "
            f"bounds={[[round(v, 2) for v in b] for b in mesh.bounds.tolist()]} | watertight={mesh.is_watertight}"
        )
        assert mesh.is_watertight, f"{out_name} must be watertight!"

    # logo_3d_centered.stl: 88mm wide x ~52.6mm tall x 20mm deep centered at Z in [-10, +10] (build_v2_enclosures.py)
    build_stl(target_width_mm=88.0, height_mm=20.0, z_offset_mm=-10.0, out_name="logo_3d_centered.stl")
    # logo_3d.stl: 82mm wide x ~49.0mm tall x 10mm deep at Z in [0, +10] (generate_all_enclosures.py / perfect_studio.py)
    build_stl(target_width_mm=82.0, height_mm=10.0, z_offset_mm=0.0, out_name="logo_3d.stl")


def main():
    rib_a, rib_v, pupil = build_brand_geometry()
    export_svg(rib_a, rib_v, os.path.join(ROOT_DIR, "av_logo.svg"))
    export_png_kit(rib_a, rib_v, pupil)
    export_3d_stls(rib_a, rib_v, pupil)
    print("\nAll Artificial Vision brand kit assets exported cleanly.")


if __name__ == "__main__":
    main()
