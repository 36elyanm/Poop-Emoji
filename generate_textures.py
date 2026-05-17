"""
Generates poop emoji textures for the Minecraft Bedrock/Education Edition add-on.
Outputs:
  poop_emoji_RP/textures/entity/poop_emoji.png  (64x64 entity texture)
  poop_emoji_RP/textures/items/poop_emoji_spawn_egg.png  (16x16 spawn egg icon)
"""

import struct
import zlib
import os

def make_png(width, height, pixels):
    """Build a minimal PNG from a flat list of (R,G,B,A) tuples, row-major."""
    def chunk(name, data):
        c = name + data
        return struct.pack('>I', len(data)) + c + struct.pack('>I', zlib.crc32(c) & 0xFFFFFFFF)

    sig = b'\x89PNG\r\n\x1a\n'
    ihdr_data = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    # RGBA mode = color type 6
    ihdr_data = struct.pack('>II', width, height) + bytes([8, 6, 0, 0, 0])

    raw = b''
    for row in range(height):
        raw += b'\x00'
        for col in range(width):
            r, g, b, a = pixels[row * width + col]
            raw += bytes([r, g, b, a])

    compressed = zlib.compress(raw, 9)

    return (sig +
            chunk(b'IHDR', ihdr_data) +
            chunk(b'IDAT', compressed) +
            chunk(b'IEND', b''))

# ── Colour palette ──────────────────────────────────────────────────────────
TRANSPARENT = (0, 0, 0, 0)
POOP_DARK   = (101, 55, 0, 255)    # dark brown outline
POOP_MID    = (139, 69, 19, 255)   # saddle brown – main body
POOP_LIGHT  = (160, 100, 40, 255)  # highlight
EYE_WHITE   = (255, 255, 255, 255)
EYE_BLACK   = (30, 20, 10, 255)
SMILE       = (50, 20, 0, 255)
SHINE       = (200, 140, 70, 255)

# ── Entity texture (64×64) ──────────────────────────────────────────────────
W, H = 64, 64
pixels = [TRANSPARENT] * (W * H)

def px(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        pixels[y * W + x] = color

def rect(x0, y0, x1, y1, color):
    for y in range(y0, y1):
        for x in range(x0, x1):
            px(x, y, color)

def outline_rect(x0, y0, x1, y1, fill, border):
    rect(x0, y0, x1, y1, fill)
    for x in range(x0, x1):
        px(x, y0, border)
        px(x, y1 - 1, border)
    for y in range(y0, y1):
        px(x0, y, border)
        px(x1 - 1, y, border)

# The 64×64 UV sheet covers all the cubes from the geo model.
# Layout (matching the uv coords in the geo):
#   (0,0)  base layer     – 10×4 box → UV footprint 40×8
#   (0,14) mid layer      – 8×4  box → UV footprint 32×8 (approx)
#   (0,26) upper layer    – 6×4  box
#   (0,36) swirl          – 4×3  box
#   (0,43) tip            – 2×2  box
#   (28,0) eyes/mouth

# Helper: fill a box-UV region with the body brown gradient
def body_region(u, v, bw, bh, base_col, dark_col, light_col):
    """Paint a simple wrap-UV panel for a box of block size bw×bh."""
    # Top face
    rect(u, v, u + bw, v + bw, light_col)
    # Front face
    rect(u + bw, v, u + 2 * bw, v + bh, base_col)
    outline_rect(u + bw, v, u + 2 * bw, v + bh, base_col, dark_col)
    # Right face
    rect(u, v + bw, u + bw, v + bw + bh, base_col)
    # Left face (back-side of right)
    rect(u + 2 * bw, v + bw, u + 3 * bw, v + bw + bh, dark_col)
    # Bottom face
    rect(u, v, u + bw, v + bw, POOP_DARK)

# Base layer (width=10, height=4)
body_region(0, 0, 10, 4, POOP_MID, POOP_DARK, POOP_LIGHT)

# Mid layer (width=8, height=4) at uv (0,14)
body_region(0, 14, 8, 4, POOP_MID, POOP_DARK, POOP_LIGHT)

# Upper layer (width=6, height=4) at uv (0,26)
body_region(0, 26, 6, 4, POOP_MID, POOP_DARK, POOP_LIGHT)

# Swirl top (width=4, height=3) at uv (0,36)
body_region(0, 36, 4, 3, POOP_MID, POOP_DARK, SHINE)

# Tip (width=2, height=2) at uv (0,43)
body_region(0, 43, 2, 2, SHINE, POOP_DARK, SHINE)

# ── Eyes and smile panel (28,0) ─────────────────────────────────────────────
# Eye whites: 2 pixels wide, 2 tall
def eye(ux, uy):
    rect(ux, uy, ux + 2, uy + 2, EYE_WHITE)
    px(ux, uy, EYE_BLACK)      # pupil top-left

# Left eye white at (28,0) size (2,2)
eye(28, 0)
# Right eye white at (28,3) size (2,2)
eye(28, 3)
# Pupils at (28,6) and (28,8)
rect(28, 6, 29, 7, EYE_BLACK)
rect(28, 8, 29, 9, EYE_BLACK)

# Smile segments at (28,10), (28,12), (28,14)
rect(28, 10, 29, 11, SMILE)
rect(28, 12, 30, 13, SMILE)
rect(28, 14, 29, 15, SMILE)

# Shine dot on body
px(12, 2, SHINE)
px(13, 2, SHINE)

os.makedirs("poop_emoji_RP/textures/entity", exist_ok=True)
with open("poop_emoji_RP/textures/entity/poop_emoji.png", "wb") as f:
    f.write(make_png(W, H, pixels))
print("Written: poop_emoji_RP/textures/entity/poop_emoji.png")

# ── Spawn egg icon (16×16) ──────────────────────────────────────────────────
EW, EH = 16, 16
egg_pixels = [TRANSPARENT] * (EW * EH)

def epx(x, y, color):
    if 0 <= x < EW and 0 <= y < EH:
        egg_pixels[y * EW + x] = color

def erect(x0, y0, x1, y1, color):
    for y in range(y0, y1):
        for x in range(x0, x1):
            epx(x, y, color)

# Draw a rough poop silhouette in 16×16
# Base
erect(3, 10, 13, 15, POOP_MID)
# Mid
erect(4, 7, 12, 11, POOP_MID)
# Upper
erect(5, 4, 11, 8, POOP_MID)
# Swirl
erect(6, 2, 10, 5, POOP_MID)
# Tip
erect(7, 0, 9, 3, SHINE)

# Eyes
erect(5, 8, 7, 10, EYE_WHITE)
erect(9, 8, 11, 10, EYE_WHITE)
epx(5, 8, EYE_BLACK)
epx(9, 8, EYE_BLACK)

# Outline
for x in range(3, 13):
    epx(x, 10, POOP_DARK)
    epx(x, 14, POOP_DARK)
for y in range(10, 15):
    epx(3, y, POOP_DARK)
    epx(12, y, POOP_DARK)

os.makedirs("poop_emoji_RP/textures/items", exist_ok=True)
with open("poop_emoji_RP/textures/items/poop_emoji_spawn_egg.png", "wb") as f:
    f.write(make_png(EW, EH, egg_pixels))
print("Written: poop_emoji_RP/textures/items/poop_emoji_spawn_egg.png")

# ── Pack icon (128×128) shared by both packs ─────────────────────────────────
IW, IH = 128, 128
icon_px = [TRANSPARENT] * (IW * IH)

def ipx(x, y, color):
    if 0 <= x < IW and 0 <= y < IH:
        icon_px[y * IW + x] = color

def irect(x0, y0, x1, y1, color):
    for y in range(y0, y1):
        for x in range(x0, x1):
            ipx(x, y, color)

BG = (34, 139, 34, 255)  # forest green background
irect(0, 0, IW, IH, BG)
# Draw a big poop centered
irect(24, 80, 104, 120, POOP_MID)   # base
irect(32, 60, 96, 85, POOP_MID)    # mid
irect(40, 40, 88, 65, POOP_MID)    # upper
irect(48, 24, 80, 45, POOP_MID)    # swirl
irect(55, 10, 73, 28, SHINE)        # tip

# Eyes
irect(36, 62, 50, 75, EYE_WHITE)
irect(78, 62, 92, 75, EYE_WHITE)
irect(38, 64, 44, 70, EYE_BLACK)
irect(80, 64, 86, 70, EYE_BLACK)
# Smile
irect(44, 50, 84, 53, SMILE)
irect(44, 53, 47, 57, SMILE)
irect(81, 53, 84, 57, SMILE)

# Outline
for x in range(24, 104):
    ipx(x, 80, POOP_DARK)
    ipx(x, 119, POOP_DARK)
for y in range(80, 120):
    ipx(24, y, POOP_DARK)
    ipx(103, y, POOP_DARK)

icon_data = make_png(IW, IH, icon_px)
for pack in ["poop_emoji_BP", "poop_emoji_RP"]:
    with open(f"{pack}/pack_icon.png", "wb") as f:
        f.write(icon_data)
    print(f"Written: {pack}/pack_icon.png")
