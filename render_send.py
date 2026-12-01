"""Render send.mp4: a 10 s vertical (720x1280) recommendation video for @hammsyyh_.

Three scenes, each ~3.33 s, drawn frame by frame with Pillow and encoded
with ffmpeg. Dark navy gradient background that slowly drifts, gold accent
text, white body text, each scene sliding up and fading in.
"""

import math
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFont

W, H = 720, 1280
FPS = 30
DURATION = 10
FRAMES = FPS * DURATION
OUT_DIR = "/tmp/send-frames"
VIDEO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "send.mp4")

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

GOLD = (232, 184, 75)
WHITE = (247, 244, 236)
MUTED = (168, 178, 198)
BG_TOP = (11, 18, 32)
BG_BOT = (22, 35, 61)


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


# (kind, size, text) lines per scene; kind picks the colour.
SCENES = [
    [
        ("gold", 54, "Follow"),
        ("white", 96, "@hammsyyh_"),
        ("muted", 40, "for AI agents, Web3"),
        ("muted", 40, "& crypto insights"),
    ],
    [
        ("white", 84, "Sharp takes."),
        ("white", 84, "Zero hype."),
        ("gold", 84, "Real signal."),
    ],
    [
        ("gold", 54, "Follow for the signal"),
        ("white", 96, "@hammsyyh_"),
        ("muted", 40, "x.com/hammsyyh_"),
    ],
]

SCENE_LEN = FRAMES // len(SCENES)


_GRADIENT = None


def bg_frame(t):
    """Vertical navy gradient, precomputed once, with a slow brightness drift."""
    global _GRADIENT
    if _GRADIENT is None:
        img = Image.new("RGB", (W, H))
        d = ImageDraw.Draw(img)
        for y in range(H):
            f = y / H
            r = int(BG_TOP[0] + (BG_BOT[0] - BG_TOP[0]) * f)
            g = int(BG_TOP[1] + (BG_BOT[1] - BG_TOP[1]) * f)
            b = int(BG_TOP[2] + (BG_BOT[2] - BG_TOP[2]) * f)
            d.line([(0, y), (W, y)], fill=(r, g, b))
        _GRADIENT = img
    factor = 1.0 + 0.04 * math.sin(t * 0.6)
    return ImageEnhance.Brightness(_GRADIENT).enhance(factor)


def draw_scene(img, scene_idx, progress):
    draw = ImageDraw.Draw(img, "RGBA")
    lines = SCENES[scene_idx]
    fonts = {
        "gold": lambda s: font(FONT_BOLD, s),
        "white": lambda s: font(FONT_BOLD, s),
        "muted": lambda s: font(FONT_REG, s),
    }
    colours = {"gold": GOLD, "white": WHITE, "muted": MUTED}
    # Slide up + fade in over the first 0.4 s of the scene.
    ease = 1 - (1 - min(progress / 0.12, 1.0)) ** 2
    y_off = int(60 * (1 - ease))
    alpha = int(255 * min(progress / 0.12, 1.0))
    heights = []
    for kind, size, text in lines:
        f = fonts[kind](size)
        # Auto-fit: shrink the line until it fits the frame with margin.
        while draw.textlength(text, font=f) > 660 and f.size > 20:
            f = fonts[kind](f.size - 4)
        heights.append((f, draw.textlength(text, font=f)))
    total = sum(f.size + 18 for f, _ in heights) - 18
    y = (H - total) // 2 + y_off
    for (kind, size, text), (f, tw) in zip(lines, heights):
        c = colours[kind] + (alpha,)
        draw.text(((W - tw) / 2, y), text, font=f, fill=c)
        y += f.size + 18
    # Thin gold rule under the block, fading in with the scene.
    draw.line([(W // 2 - 90, y + 30), (W // 2 + 90, y + 30)],
              fill=GOLD + (alpha,), width=4)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for i in range(FRAMES):
        t = i / FPS
        scene_idx = min(i // SCENE_LEN, len(SCENES) - 1)
        progress = (i % SCENE_LEN) / SCENE_LEN
        img = bg_frame(t)
        draw_scene(img, scene_idx, progress)
        img.save(os.path.join(OUT_DIR, f"frame{i:04d}.png"))
        if i % 60 == 0:
            print(f"frame {i}/{FRAMES}")
    cmd = [
        "ffmpeg", "-y", "-framerate", str(FPS),
        "-i", os.path.join(OUT_DIR, "frame%04d.png"),
        "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", VIDEO,
    ]
    subprocess.run(cmd, check=True, capture_output=True, text=True)
    print("wrote", VIDEO)


if __name__ == "__main__":
    main()
