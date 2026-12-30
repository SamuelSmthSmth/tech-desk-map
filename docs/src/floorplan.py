#!/usr/bin/env python3
"""Draw the church floor plan from rough metre measurements.

Run:  python3 docs/src/floorplan.py
Writes docs/floorplan.html and docs/floorplan.png.
"""
from __future__ import annotations

import math
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape

DOCS = Path(__file__).resolve().parents[1]

# ---------------- change these numbers (metres) ----------------
CHAIR = 0.50
PILLAR_W = 0.75
PILLAR_GAP_CHAIRS = 8.3
STAGE_CHAIRS_W = 8
STAGE_CHAIRS_D = 4
STAGE_BAND_GAP = 2.30
BAND_EXTRA_RIGHT = 1.5 * CHAIR  # 1.5 chairs wider to the right
BAND_DEPTH = 3.00               # guess
ROW_PITCH = 1.00                # assumed 0.50 chair + 0.50 person
STAGE_TO_DESK_ROWS = 8
DESK_W, DESK_D = 1.80, 0.70
PILLAR_ROWS_FROM_STAGE = 5
REAR_GAP = 0.70                 # space behind desk for sitting chairs against back wall
SITTING_CHAIRS = 3              # operator chairs behind desk, against the wall
EAR_H = 1.20                    # guess
MAIN_H = 2.00                   # approx: L on cabinet, R on side-room roof
SUB_H = 0.40                    # guess, acoustic centre
MAIN_L = (4.30, 1.60)           # guess, x/y from room top-left
MAIN_R = (12.90, 0.35)          # on the roof corner of the right side room
AIM_FRACTION = 2 / 3            # aim point down the 8 m stage-to-desk depth
CEILING_H = 7.5                 # back flat ceiling, your estimate; may be 8 m or more
DOME_RISE = 3.0                 # front dome peak above the flat ceiling (from you)
DOME_PEAK_H = CEILING_H + DOME_RISE
DOME_SPAN_MIN, DOME_SPAN_MAX = 5.0, 7.0   # guess: front 5-7 m of room under the dome
CURTAIN_AMP = 0.05              # curtain fold: max 5 cm from flat
CURTAIN_T = 0.01                # cloth 1 cm thick
CURTAIN_K = 0.8                 # fold shape: 5 cm * sin(0.8 * t), t in metres
CURTAIN_WAVE = 2 * math.pi / CURTAIN_K   # ~7.85 m between crests (gentle waves)
SPK_DISP_H, SPK_DISP_V = 90, 60  # Power Dynamics generic 15" 2-way spread (degrees)
SPK_SENS = 96                   # dB per W at 1 m
SPK_MAX_SPL = 127               # dB peak
DX168 = (10.90, 2.20)           # approx 2 m right of stage, closer to band

# chair slots kept in each 8-chair pillar gap (0 = far left, 7 = far right)
FRONT_KEEP = (0, 1, 2, 5, 6, 7)  # 3 + 3; 2-slot aisle between
DESK_LEFT_KEEP = (0, 1, 2, 5, 6, 7)
DESK_CENTER_KEEP = (0, 1, 2, 5, 6, 7)
# right gap on the desk row has no aisle: 6 chairs placed together

# ---------------- derived geometry ----------------
PILLAR_GAP = PILLAR_GAP_CHAIRS * CHAIR
PILLAR_GRID_W = 3 * PILLAR_GAP + 2 * PILLAR_W
ROOM_W = PILLAR_GRID_W + BAND_EXTRA_RIGHT
STAGE_W = STAGE_CHAIRS_W * CHAIR
STAGE_D = STAGE_CHAIRS_D * CHAIR
STAGE_TO_DESK = STAGE_TO_DESK_ROWS * ROW_PITCH

GAP_X = [
    (0.0, PILLAR_GAP),
    (PILLAR_GAP + PILLAR_W, 2 * PILLAR_GAP + PILLAR_W),
    (2 * (PILLAR_GAP + PILLAR_W), 2 * (PILLAR_GAP + PILLAR_W) + PILLAR_GAP),
]
PILLARS_X = [
    (PILLAR_GAP, PILLAR_GAP + PILLAR_W),
    (2 * PILLAR_GAP + PILLAR_W, 2 * PILLAR_GAP + 2 * PILLAR_W),
]
STAGE_X0 = PILLAR_GAP + PILLAR_W + (PILLAR_GAP - STAGE_W) / 2
STAGE_X1 = STAGE_X0 + STAGE_W
STAGE_FRONT = STAGE_D
PILLAR_Y = STAGE_FRONT + PILLAR_ROWS_FROM_STAGE * ROW_PITCH  # front face of pillars
PILLAR_CY = PILLAR_Y + PILLAR_W / 2
BAND_X0 = STAGE_X1 + STAGE_BAND_GAP
BAND_W = ROOM_W - BAND_X0
DESK_CX = STAGE_X0 + STAGE_W / 2
DESK_X0 = DESK_CX - DESK_W / 2
DESK_FRONT = STAGE_FRONT + STAGE_TO_DESK
DESK_BACK = DESK_FRONT + DESK_D
ROOM_D = DESK_BACK + REAR_GAP

ROW_SLOTS_EMPTY = (1, 2, 6, 7)
FRONT_ROWS = 3                  # rows on the stage side of the pillars
CHAIRS_PER_GAP = len(FRONT_KEEP)                         # 6
CHAIRS_PER_FRONT_ROW = 3 * CHAIRS_PER_GAP + 2             # 20 (2 pillar-column chairs)
CHAIRS_PER_DESK_ROW = 3 * CHAIRS_PER_GAP                  # 18 (right gap: 6 together)
CONGREGATION_CHAIRS = FRONT_ROWS * CHAIRS_PER_FRONT_ROW + CHAIRS_PER_DESK_ROW
CHAIRS_TOTAL = CONGREGATION_CHAIRS + SITTING_CHAIRS


# ---------------- audio geometry (distance-only estimates) ----------------
def hdist(a, b):
    return math.hypot(b[0] - a[0], b[1] - a[1])


def dist(a, b, dh=0.0):
    return math.sqrt(hdist(a, b) ** 2 + dh ** 2)


DESK_C = (DESK_CX, (DESK_FRONT + DESK_BACK) / 2)
FRONT_ROW_C = (DESK_CX, STAGE_FRONT + 2 * ROW_PITCH + 0.75)
NEAR_LEFT_C = (3.825, FRONT_ROW_C[1])
AIM_C = (DESK_CX, STAGE_FRONT + STAGE_TO_DESK * AIM_FRACTION)


def toe_deg(src):
    return math.degrees(math.atan2(abs(AIM_C[0] - src[0]), AIM_C[1] - src[1]))


TOE_L = toe_deg(MAIN_L)
TOE_R = toe_deg(MAIN_R)
D_L_DESK = dist(MAIN_L, DESK_C, MAIN_H - EAR_H)
D_R_DESK = dist(MAIN_R, DESK_C, MAIN_H - EAR_H)
LEVEL_R = 20 * math.log10(D_R_DESK / D_L_DESK)
D_L_FRONT = dist(MAIN_L, FRONT_ROW_C, MAIN_H - EAR_H)
D_L_NEAR_LEFT = dist(MAIN_L, NEAR_LEFT_C, MAIN_H - EAR_H)
SPREAD_L = 20 * math.log10(D_L_DESK / D_L_FRONT)
SPREAD_NEAR_LEFT = 20 * math.log10(D_L_DESK / D_L_NEAR_LEFT)
MAIN_PATH = dist(MAIN_L, DESK_C, MAIN_H - EAR_H)
SUB_PATH = dist(MAIN_L, DESK_C, EAR_H - SUB_H)
SUB_DT_MS = (MAIN_PATH - SUB_PATH) / 343 * 1000
SPEED_OF_SOUND = 343.0
ROOM_VOLUME_FLAT = ROOM_W * ROOM_D * CEILING_H
DOME_EXTRA_MIN = ROOM_W * DOME_SPAN_MIN * (2 / math.pi) * DOME_RISE
DOME_EXTRA_MAX = ROOM_W * DOME_SPAN_MAX * (2 / math.pi) * DOME_RISE
ROOM_VOLUME_MIN = ROOM_VOLUME_FLAT + DOME_EXTRA_MIN
ROOM_VOLUME_MAX = ROOM_VOLUME_FLAT + DOME_EXTRA_MAX
MODE_W = SPEED_OF_SOUND / (2 * ROOM_W)
MODE_L = SPEED_OF_SOUND / (2 * ROOM_D)
MODE_H = SPEED_OF_SOUND / (2 * CEILING_H)


def curtain_area_ratio():
    """Cloth area / flat wall area for y = A sin(kx), extruded downward."""
    n = 2000
    dx = CURTAIN_WAVE / n
    arc = sum(
        math.sqrt(1 + (CURTAIN_AMP * CURTAIN_K * math.cos(CURTAIN_K * (i + 0.5) * dx)) ** 2) * dx
        for i in range(n)
    )
    return arc / CURTAIN_WAVE


CURTAIN_AREA_RATIO = curtain_area_ratio()
SPK_HALF_W_DESK = D_L_DESK * math.tan(math.radians(SPK_DISP_H / 2))
ANG_L_FRONT = math.degrees(math.atan2(MAIN_H - EAR_H, hdist(MAIN_L, FRONT_ROW_C)))
ANG_R_FRONT = math.degrees(math.atan2(MAIN_H - EAR_H, hdist(MAIN_R, FRONT_ROW_C)))
ANG_L_DESK = math.degrees(math.atan2(MAIN_H - EAR_H, hdist(MAIN_L, DESK_C)))
ANG_R_DESK = math.degrees(math.atan2(MAIN_H - EAR_H, hdist(MAIN_R, DESK_C)))
ANG_MIN = min(ANG_R_DESK, ANG_L_DESK)
ANG_MAX = max(ANG_L_FRONT, ANG_R_FRONT)

# ---------------- SVG drawing ----------------
W, H = 1700, 1160
S = 60.0
X0, Y0 = 82.0, 150.0


def PX(x):
    return X0 + x * S


def PY(y):
    return Y0 + y * S


out = []
add = out.append

CSS = """
  :root{color-scheme:dark}
  *{box-sizing:border-box}
  html,body{margin:0;width:1700px;height:1160px;background:#05090d;overflow:hidden;
    font-family:"Adwaita Sans","Aptos","Segoe UI",system-ui,-apple-system,Arial,sans-serif}
  svg{display:block;width:1700px;height:1160px}
  .panel-title{font:600 10.5px "Hack","JetBrains Mono","DejaVu Sans Mono",monospace;letter-spacing:.14em;fill:#8fa3b3}
  .body-soft{font-size:12.5px;fill:#aebecb}
  .halo{paint-order:stroke;stroke:#081017;stroke-width:4px;stroke-linejoin:round}
"""

add(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Tech Desk — Church floor plan (room facts: dome, curtains, Pd)</title><style>{CSS}</style></head><body>')
add(f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">')
add('<defs>')
add(f'<clipPath id="roomClip"><rect x="{X0}" y="{Y0}" width="{ROOM_W*S:.1f}" height="{ROOM_D*S:.1f}"/></clipPath>')
add(f'<pattern id="grid1" width="{S}" height="{S}" patternUnits="userSpaceOnUse" x="{X0}" y="{Y0}"><path d="M {S} 0 L 0 0 0 {S}" fill="none" stroke="#14232d" stroke-width="1"/></pattern>')
add('<pattern id="pillarHatch" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="7" stroke="#718391" stroke-width="1.4" opacity=".5"/></pattern>')
add('<radialGradient id="bgGlow" cx="35%" cy="35%" r="75%"><stop offset="0%" stop-color="#0b1720"/><stop offset="100%" stop-color="#05090d"/></radialGradient>')
add('<marker id="arrowCoral" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#ffd1c6"/></marker>')
add('<marker id="arrowDim" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto-start-reverse"><path d="M0,0 L7,3.5 L0,7 Z" fill="#93a7b7"/></marker>')
add('</defs>')
add(f'<rect width="{W}" height="{H}" fill="url(#bgGlow)"/>')

# header
add('<circle cx="45" cy="42" r="10" fill="none" stroke="#f5f5f5" stroke-width="2"/><circle cx="45" cy="42" r="3" fill="#f5f5f5"/>')
add('<text x="66" y="46" font-size="14" font-weight="700" letter-spacing="2.2" fill="#f5f5f5" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace">TECH DESK</text>')
add('<line x1="196" y1="34" x2="196" y2="50" stroke="#243440"/>')
add('<text x="208" y="46" font-size="11" fill="#8fa3b3" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace" letter-spacing=".6">CHURCH FLOOR PLAN</text>')
add('<text x="33" y="80" font-size="27" font-weight="700" fill="#f5f8fa">SQ5 room plan <tspan fill="#f5b544">— room facts · dome, curtains, Pd</tspan></text>')
add(f'<text x="34" y="99" font-size="12.5" fill="#8fa3b3">Built from rough sizes · drawn to scale · 1 m grid · stage at top, tech desk at the back · ceiling: flat back {CEILING_H:.1f} m + front dome ≈ {DOME_PEAK_H:.1f} m (guess)</text>')
add('<text x="1668" y="46" text-anchor="end" font-size="10.5" fill="#7f92a2" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace" letter-spacing=".8">29 DEC 2026 · REV E</text>')

# room floor, grid, zones
add(f'<rect x="{X0}" y="{Y0}" width="{ROOM_W*S:.1f}" height="{ROOM_D*S:.1f}" fill="#081017"/>')
add(f'<rect x="{X0}" y="{Y0}" width="{ROOM_W*S:.1f}" height="{ROOM_D*S:.1f}" fill="url(#grid1)" clip-path="url(#roomClip)"/>')
# full room walls (tech desk sits at the back wall)
add(f'<rect x="{X0:.1f}" y="{Y0:.1f}" width="{ROOM_W*S:.1f}" height="{ROOM_D*S:.1f}" fill="none" stroke="#a8bac7" stroke-width="2.2"/>')
# thick black curtains on the front (top) and back (bottom) walls only
for yy in (0.035, ROOM_D - 0.035):
    add(f'<line x1="{X0+5:.1f}" y1="{PY(yy):.1f}" x2="{X0+ROOM_W*S-5:.1f}" y2="{PY(yy):.1f}" stroke="#4b5c69" stroke-width="5" stroke-linecap="round"/>')
    add(f'<line x1="{X0+8:.1f}" y1="{PY(yy):.1f}" x2="{X0+ROOM_W*S-8:.1f}" y2="{PY(yy):.1f}" stroke="#9fb0bd" stroke-width="1" stroke-dasharray="2 6" opacity=".8"/>')
add(f'<rect x="{PX(STAGE_X0):.1f}" y="{PY(0):.1f}" width="{STAGE_W*S:.1f}" height="{STAGE_D*S:.1f}" rx="12" fill="rgba(245,181,68,.09)" stroke="#f5b544" stroke-width="1.8"/>')
add(f'<rect x="{PX(BAND_X0):.1f}" y="{PY(0):.1f}" width="{BAND_W*S:.1f}" height="{BAND_DEPTH*S:.1f}" rx="12" fill="rgba(143,180,201,.07)" stroke="#88a7ba" stroke-width="1.5" stroke-dasharray="6 5"/>')

# empty row strips (keep the band column clear for the first two slots)
for slot in ROW_SLOTS_EMPTY:
    y_top = STAGE_FRONT + (slot - 1) * ROW_PITCH
    x_left = 0.08
    x_right = (BAND_X0 - 0.08) if slot in (1, 2) else (ROOM_W - 0.08)
    add(f'<rect x="{PX(x_left):.1f}" y="{PY(y_top+0.06):.1f}" width="{(x_right-x_left)*S:.1f}" height="{(ROW_PITCH-0.12)*S:.1f}" rx="7" fill="none" stroke="#364b5a" stroke-width="1.1" stroke-dasharray="4 5"/>')
    xc = (x_left + x_right) / 2
    add(f'<text x="{PX(xc):.1f}" y="{PY(y_top + ROW_PITCH/2 + 0.075):.1f}" text-anchor="middle" font-size="10" letter-spacing="1.6" fill="#5e7586" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace" class="halo">EMPTY ROW SPACE</text>')

def chair_cell(x, y):
    add(f'<rect x="{PX(x+0.035):.1f}" y="{PY(y+0.035):.1f}" width="{(CHAIR-0.07)*S:.1f}" height="{(CHAIR-0.07)*S:.1f}" rx="5" fill="#ff8c78" fill-opacity=".42" stroke="#ff9c88" stroke-width="1.2"/>')


def draw_row(slot_top, keep_sets, pillar_chairs=False):
    y = slot_top + 0.50
    for (g0, _), keep in zip(GAP_X, keep_sets):
        if keep is None:
            # right gap on the desk row: no aisle, 6 chairs together
            start = g0 + (PILLAR_GAP - CHAIRS_PER_GAP * CHAIR) / 2
            for i in range(CHAIRS_PER_GAP):
                chair_cell(start + i * CHAIR, y)
        else:
            start = g0 + (PILLAR_GAP - 8 * CHAIR) / 2
            for i in keep:
                chair_cell(start + i * CHAIR, y)
    if pillar_chairs:
        for (p0, p1) in PILLARS_X:
            pc = (p0 + p1) / 2
            chair_cell(pc - CHAIR / 2, y)


# three rows just after the pillar (stage side): 3 | aisle 2 | 3, plus pillar chair
for slot in range(3, 3 + FRONT_ROWS):
    draw_row(STAGE_FRONT + (slot - 1) * ROW_PITCH, (FRONT_KEEP, FRONT_KEEP, FRONT_KEEP), pillar_chairs=True)
# desk row: left and centre aisles, no right aisle
draw_row(STAGE_FRONT + (8 - 1) * ROW_PITCH, (DESK_LEFT_KEEP, DESK_CENTER_KEEP, None))
# sitting chairs behind desk, against the back wall
SIT_Y = DESK_BACK + (REAR_GAP - CHAIR) / 2
SIT_X0 = DESK_CX - SITTING_CHAIRS * CHAIR / 2
for i in range(SITTING_CHAIRS):
    chair_cell(SIT_X0 + i * CHAIR, SIT_Y)

# room finish notes in the free bottom-left area
add(f'<text x="{PX(0.30):.1f}" y="{PY(10.30):.1f}" font-size="8.8" font-weight="700" letter-spacing="1.2" fill="#8fa3b3" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace">ROOM FINISHES (FROM YOU)</text>')
finishes = [
    'Floor: carpet (main + stage) · 81 chairs: padded, metal frame',
    'Pillars + other parts: stone',
    'Curtains: thick black, front + back walls only; stage sides ≈1 m',
    f'Folds: {CURTAIN_AMP*100:.0f} cm·sin({CURTAIN_K}t), {CURTAIN_T*100:.0f} cm cloth → ≈flat area, ≈5 cm air gap',
    f'Ceiling: back flat ≈{CEILING_H:.1f} m (guess); front dome +{DOME_RISE:.0f} m → ≈{DOME_PEAK_H:.1f} m',
]
for i, line in enumerate(finishes):
    fy = 10.505 + i * 0.185
    add(f'<text x="{PX(0.30):.1f}" y="{PY(fy):.1f}" font-size="9.3" fill="#93a7b7">{escape(line)}</text>')

# stage label + LED screen
add(f'<rect x="{PX(5.35):.1f}" y="{PY(0.10):.1f}" width="{3.25*S:.1f}" height="{0.22*S:.1f}" rx="4" fill="rgba(111,184,255,.18)" stroke="#6fb8ff" stroke-width="1.3"/>')
add(f'<text x="{PX(6.975):.1f}" y="{PY(0.10+0.158):.1f}" text-anchor="middle" font-size="9.5" fill="#9bcbff" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace" letter-spacing=".5">LED SCREEN</text>')
add(f'<text x="{PX(6.975):.1f}" y="{PY(0.68):.1f}" text-anchor="middle" font-size="12" font-weight="700" letter-spacing="2" fill="#f5b544" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace">STAGE</text>')
add(f'<text x="{PX(6.975):.1f}" y="{PY(0.96):.1f}" text-anchor="middle" font-size="10.5" fill="#d9b264">4.00 × 2.00 m · 8 × 4 chairs</text>')


def wedge(cx, cy, w, h, angle, label):
    add(f'<g transform="translate({PX(cx):.1f} {PY(cy):.1f}) rotate({angle})">')
    add(f'<rect x="{-w*S/2:.1f}" y="{-h*S/2:.1f}" width="{w*S:.1f}" height="{h*S:.1f}" rx="5" fill="#ff8c78" stroke="#ffd1c6" stroke-width="1.2"/>')
    add(f'<text x="0" y="{h*S/2 - 6:.1f}" text-anchor="middle" font-size="8.5" font-weight="700" fill="#24110d" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace">{label}</text>')
    add(f'<path d="M 0 {-h*S/2+3:.1f} L 0 {-h*S/2-6:.1f}" stroke="#ffd1c6" stroke-width="2" marker-end="url(#arrowCoral)"/>')
    add('</g>')


wedge(5.45, 1.74, 0.66, 0.36, -7, 'W1')
wedge(8.50, 1.74, 0.66, 0.36, 7, 'W2')

# pillars
for (p0, p1), name in zip(PILLARS_X, ('P1', 'P2')):
    cx = (p0 + p1) / 2
    add(f'<rect x="{PX(cx-PILLAR_W/2):.1f}" y="{PY(PILLAR_Y):.1f}" width="{PILLAR_W*S:.1f}" height="{PILLAR_W*S:.1f}" rx="6" fill="#2a3945" stroke="#b7c6d1" stroke-width="1.6"/>')
    add(f'<rect x="{PX(cx-PILLAR_W/2):.1f}" y="{PY(PILLAR_Y):.1f}" width="{PILLAR_W*S:.1f}" height="{PILLAR_W*S:.1f}" rx="6" fill="url(#pillarHatch)"/>')
    add(f'<text x="{PX(cx):.1f}" y="{PY(PILLAR_CY+0.10):.1f}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#f1f6f9" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace" class="halo">{name}</text>')

# desk
add(f'<rect x="{PX(DESK_X0):.1f}" y="{PY(DESK_FRONT):.1f}" width="{DESK_W*S:.1f}" height="{DESK_D*S:.1f}" rx="7" fill="rgba(79,214,184,.17)" stroke="#4fd6b8" stroke-width="1.8"/>')
add(f'<text x="{PX(DESK_CX):.1f}" y="{PY(DESK_FRONT+0.29):.1f}" text-anchor="middle" font-size="9.5" font-weight="700" letter-spacing="1.1" fill="#7ce6d2" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace">TECH DESK</text>')
add(f'<text x="{PX(DESK_CX):.1f}" y="{PY(DESK_FRONT+0.55):.1f}" text-anchor="middle" font-size="8.7" fill="#9ee8da">1.80 × 0.70 m</text>')


def speaker_box(cx, cy, w, h, toe, label, ring=False, label_size=11):
    add(f'<g transform="translate({PX(cx):.1f} {PY(cy):.1f})">')
    if ring:
        add(f'<circle r="{0.46*S:.1f}" fill="rgba(245,181,68,.10)" stroke="#f5b544" stroke-width="1.5" stroke-dasharray="5 4"/>')
    add(f'<g transform="rotate({toe})">')
    add(f'<rect x="{-w*S/2:.1f}" y="{-h*S/2:.1f}" width="{w*S:.1f}" height="{h*S:.1f}" rx="6" fill="#ff8c78" stroke="#ffe0d8" stroke-width="1.3"/>')
    add(f'<path d="M 0 {h*S/2:.1f} L 0 {h*S/2+13:.1f}" stroke="#ffb3a2" stroke-width="2.2" marker-end="url(#arrowCoral)"/>')
    add(f'<text x="0" y="{label_size*0.34:.1f}" text-anchor="middle" font-size="{label_size}" font-weight="700" fill="#26110d" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace">{label}</text>')
    add('</g></g>')


speaker_box(*MAIN_L, 0.78, 0.36, -TOE_L, 'L', ring=True)
speaker_box(*MAIN_R, 0.60, 0.30, TOE_R, 'R', label_size=10)
add(f'<text x="{PX(0.28):.1f}" y="{PY(0.55):.1f}" font-size="10.5" font-weight="600" fill="#ffc7ba">Main L on cabinet ≈ 2 m up</text>')
add(f'<text x="{PX(0.28):.1f}" y="{PY(0.82):.1f}" font-size="10.5" fill="#f5b544">Sub below on floor</text>')
add(f'<text x="{PX(0.28):.1f}" y="{PY(1.05):.1f}" font-size="9.3" fill="#8fa3b3">cabinet is not a solid stand</text>')

# band contents
def mon_box(cx, cy, label, w=0.44, h=0.27, angle=0):
    add(f'<g transform="translate({PX(cx):.1f} {PY(cy):.1f}) rotate({angle})">')
    add(f'<rect x="{-w*S/2:.1f}" y="{-h*S/2:.1f}" width="{w*S:.1f}" height="{h*S:.1f}" rx="4" fill="#ffb29f" stroke="#ffe2db" stroke-width="1"/>')
    add(f'<text x="0" y="{h*S/2-5:.1f}" text-anchor="middle" font-size="8" font-weight="700" fill="#26110d" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace">{label}</text>')
    add('</g>')


add(f'<circle cx="{PX(11.95):.1f}" cy="{PY(0.98):.1f}" r="{0.25*S:.1f}" fill="rgba(111,184,255,.20)" stroke="#9bcbff" stroke-width="1.4"/>')
add(f'<circle cx="{PX(12.28):.1f}" cy="{PY(0.82):.1f}" r="{0.13*S:.1f}" fill="rgba(111,184,255,.20)" stroke="#9bcbff" stroke-width="1.2"/>')
add(f'<circle cx="{PX(11.75):.1f}" cy="{PY(0.72):.1f}" r="{0.10*S:.1f}" fill="rgba(111,184,255,.20)" stroke="#9bcbff" stroke-width="1.1"/>')
add(f'<circle cx="{PX(12.02):.1f}" cy="{PY(0.66):.1f}" r="{0.10*S:.1f}" fill="rgba(111,184,255,.20)" stroke="#9bcbff" stroke-width="1.1"/>')
add(f'<text x="{PX(11.96):.1f}" y="{PY(1.37):.1f}" text-anchor="middle" font-size="8.5" fill="#9bcbff" class="halo">drums</text>')
add(f'<rect x="{PX(13.14):.1f}" y="{PY(0.75):.1f}" width="{0.62*S:.1f}" height="{0.30*S:.1f}" rx="4" fill="rgba(245,181,68,.14)" stroke="#f5b544" stroke-width="1.2"/>')
add(f'<text x="{PX(13.45):.1f}" y="{PY(0.945):.1f}" text-anchor="middle" font-size="8.3" fill="#f5cd83">bass amp</text>')
# keyboard on the right side, long axis along the room depth (player faces left/centre)
add(f'<g transform="translate({PX(13.80):.1f} {PY(1.72):.1f}) rotate(82)"><rect x="{-0.58*S:.1f}" y="{-0.13*S:.1f}" width="{1.16*S:.1f}" height="{0.26*S:.1f}" rx="4" fill="rgba(195,155,255,.18)" stroke="#c39bff" stroke-width="1.3"/><text x="0" y="3" text-anchor="middle" font-size="8.3" fill="#d9c2ff">keys</text></g>')
# percussion near right/front
add(f'<circle cx="{PX(14.42):.1f}" cy="{PY(2.30):.1f}" r="{0.17*S:.1f}" fill="rgba(111,184,255,.16)" stroke="#9bcbff" stroke-width="1.2"/>')
add(f'<circle cx="{PX(14.23):.1f}" cy="{PY(2.70):.1f}" r="{0.15*S:.1f}" fill="rgba(111,184,255,.16)" stroke="#9bcbff" stroke-width="1.2"/>')
add(f'<text x="{PX(14.36):.1f}" y="{PY(2.92):.1f}" text-anchor="middle" font-size="8" fill="#9bcbff" class="halo">perc.</text>')
# DX168 stage box: approximately 2 m to the right of the stage, near the band
dx, dy = DX168
add(f'<rect x="{PX(dx-0.28):.1f}" y="{PY(dy-0.17):.1f}" width="{0.56*S:.1f}" height="{0.34*S:.1f}" rx="5" fill="rgba(245,181,68,.16)" stroke="#f5b544" stroke-width="1.3"/>')
add(f'<text x="{PX(dx):.1f}" y="{PY(dy+0.07):.1f}" text-anchor="middle" font-size="8.8" font-weight="700" fill="#f5cd83" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace">DX168</text>')
mon_box(11.58, 0.34, 'B2')
mon_box(13.65, 0.34, 'B3', w=0.40, h=0.25)
mon_box(14.40, 1.38, 'B4')
mon_box(13.70, 2.58, 'B5', angle=-22)
add(f'<g transform="translate({PX(12.12):.1f} {PY(2.72):.1f}) rotate(-18)">')
add(f'<rect x="{-0.29*S:.1f}" y="{-0.16*S:.1f}" width="{0.58*S:.1f}" height="{0.32*S:.1f}" rx="4" fill="#ff8c78" stroke="#ffe2db" stroke-width="1.1"/>')
add(f'<text x="0" y="{0.16*S-5:.1f}" text-anchor="middle" font-size="8" font-weight="700" fill="#26110d" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace">B1</text>')
add('</g>')
band_cx = (BAND_X0 + ROOM_W) / 2
add(f'<text x="{PX(band_cx):.1f}" y="{PY(3.48):.1f}" text-anchor="middle" font-size="11" font-weight="700" letter-spacing="1.6" fill="#a9c2d3" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace" class="halo">BAND AREA</text>')
add(f'<text x="{PX(band_cx):.1f}" y="{PY(3.73):.1f}" text-anchor="middle" font-size="9.5" fill="#879eaf" class="halo">≈ {BAND_W + 1e-9:.2f} × {BAND_DEPTH:.2f} m (depth guess)</text>')

# stage-band gap
gy = 2.70
add(f'<line x1="{PX(STAGE_X1)+4:.1f}" y1="{PY(gy):.1f}" x2="{PX(BAND_X0)-4:.1f}" y2="{PY(gy):.1f}" stroke="#93a7b7" stroke-width="1.2" marker-start="url(#arrowDim)" marker-end="url(#arrowDim)"/>')
add(f'<text x="{PX((STAGE_X1+BAND_X0)/2):.1f}" y="{PY(gy-0.16):.1f}" text-anchor="middle" font-size="10.5" fill="#c3d2dd" class="halo">2.30 m gap</text>')

# dimensions
ytd = 130
add(f'<line x1="{X0:.1f}" y1="{ytd}" x2="{X0+ROOM_W*S:.1f}" y2="{ytd}" stroke="#93a7b7" stroke-width="1.2" marker-start="url(#arrowDim)" marker-end="url(#arrowDim)"/>')
for xx in (X0, X0 + ROOM_W * S):
    add(f'<line x1="{xx:.1f}" y1="{ytd-7}" x2="{xx:.1f}" y2="{ytd+7}" stroke="#93a7b7" stroke-width="1.2"/>')
add(f'<text x="{X0+ROOM_W*S/2:.1f}" y="{ytd-9}" text-anchor="middle" font-size="11.5" fill="#c3d2dd" class="halo">14.70 m room width · 13.95 m pillar grid + 0.75 m band extension</text>')
xover = 24
add(f'<line x1="{xover}" y1="{Y0:.1f}" x2="{xover}" y2="{Y0+ROOM_D*S:.1f}" stroke="#93a7b7" stroke-width="1.2" marker-start="url(#arrowDim)" marker-end="url(#arrowDim)"/>')
for yy in (Y0, Y0 + ROOM_D * S):
    add(f'<line x1="{xover-6}" y1="{yy:.1f}" x2="{xover+6}" y2="{yy:.1f}" stroke="#93a7b7" stroke-width="1.2"/>')
add(f'<text x="13" y="{Y0+ROOM_D*S/2:.1f}" text-anchor="middle" font-size="10.2" fill="#c3d2dd" transform="rotate(-90 13 {Y0+ROOM_D*S/2:.1f})">11.40 m room depth</text>')
xseg = 55
ticks_y = [Y0, PY(STAGE_FRONT), PY(DESK_FRONT), PY(ROOM_D)]
add(f'<line x1="{xseg}" y1="{ticks_y[0]:.1f}" x2="{xseg}" y2="{ticks_y[-1]:.1f}" stroke="#53697a" stroke-width="1.1"/>')
for ty in ticks_y:
    add(f'<line x1="{xseg-5}" y1="{ty:.1f}" x2="{xseg+5}" y2="{ty:.1f}" stroke="#93a7b7" stroke-width="1.2"/>')
for (ym0, ym1, txt) in ((0, STAGE_FRONT, 'stage 2.00'), (STAGE_FRONT, DESK_FRONT, '8.00 m · 8 rows'), (DESK_FRONT, ROOM_D, 'desk + chairs 1.40')):
    yc = PY((ym0 + ym1) / 2)
    add(f'<text x="43" y="{yc:.1f}" text-anchor="middle" font-size="9.7" fill="#93a7b7" transform="rotate(-90 43 {yc:.1f})" class="halo">{escape(txt)}</text>')
ychain = 868
bounds = [0.0, PILLAR_GAP, PILLAR_GAP + PILLAR_W, 2 * PILLAR_GAP + PILLAR_W, 2 * PILLAR_GAP + 2 * PILLAR_W, PILLAR_GRID_W, ROOM_W]
labels = ['4.15', '0.75', '4.15', '0.75', '4.15', '0.75']
add(f'<line x1="{PX(bounds[0]):.1f}" y1="{ychain}" x2="{PX(bounds[-1]):.1f}" y2="{ychain}" stroke="#93a7b7" stroke-width="1.2"/>')
for b in bounds:
    add(f'<line x1="{PX(b):.1f}" y1="{ychain-5}" x2="{PX(b):.1f}" y2="{ychain+5}" stroke="#93a7b7" stroke-width="1.2"/>')
for i, lab in enumerate(labels):
    xc = PX((bounds[i] + bounds[i + 1]) / 2)
    add(f'<text x="{xc:.1f}" y="{ychain-9}" text-anchor="middle" font-size="10.2" fill="#c3d2dd">{lab}</text>')
    if i in (1, 3):
        add(f'<text x="{xc:.1f}" y="{ychain+18}" text-anchor="middle" font-size="8.5" fill="#7f92a2" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace">pillar</text>')
    if i == 5:
        add(f'<text x="{xc:.1f}" y="{ychain+18}" text-anchor="middle" font-size="8.5" fill="#7f92a2" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace">ext.</text>')
add(f'<text x="{PX(ROOM_W/2):.1f}" y="{ychain+40}" text-anchor="middle" font-size="11" fill="#8fa3b3">Stage 4.00 m sits in the middle gap (4.15 m) · band +0.75 m to the right · chairs stop at tech desk</text>')

# scale bar
sbx, sby = X0, 938
for i in range(5):
    add(f'<rect x="{sbx+i*S:.1f}" y="{sby}" width="{S}" height="7" fill="{"#dbe7ef" if i % 2 == 0 else "#405566"}" stroke="#8fa3b3" stroke-width=".8"/>')
for i in range(6):
    add(f'<text x="{sbx+i*S:.1f}" y="{sby+23}" text-anchor="middle" font-size="9.5" fill="#93a7b7" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace">{i}</text>')
add(f'<text x="{sbx+5*S+14:.1f}" y="{sby+23}" font-size="10" fill="#8fa3b3">metres</text>')

# row key card under the plan
ckx, cky, ckw, ckh = X0, 986, ROOM_W * S, 154
add(f'<rect x="{ckx:.1f}" y="{cky:.1f}" width="{ckw:.1f}" height="{ckh:.1f}" rx="10" fill="#070d12" stroke="#1c2a35" stroke-width="1.2"/>')
add(f'<text x="{ckx+18:.1f}" y="{cky+25:.1f}" class="panel-title">ROW KEY — AS DRAWN</text>')
rowkey = [
    'Front rows (×3): 3 · aisle 2 · 3 + pillar chair + 3 · aisle 2 · 3 + pillar chair + 3 · aisle 2 · 3',
    'Desk row: 3 · aisle 2 · 3 + 3 · aisle 2 · 3 + 6 together (no right aisle; count guess)',
    'Behind desk: 3 sitting chairs against back wall (count guess) · no seating rows behind desk',
    'Pillar-column chairs: 2 per front row × 3 rows = 6',
    'Right 0.75 m strip is band extension only — no chairs.',
]
yy = cky + 50
for line in rowkey:
    add(f'<text x="{ckx+18:.1f}" y="{yy:.1f}" font-size="11.5" fill="#aebecb">{escape(line)}</text>')
    yy += 22.5

# right panel
PXp, PYp, PWp, PHp = 1008, 110, 660, 1040
add(f'<rect x="{PXp}" y="{PYp}" width="{PWp}" height="{PHp}" rx="14" fill="#070d12" stroke="#1c2a35" stroke-width="1.2"/>')
px = PXp + 24


def panel_head(y, txt):
    add(f'<text x="{px}" y="{y}" class="panel-title">{escape(txt.upper())}</text>')
    add(f'<line x1="{px}" y1="{y+9}" x2="{PXp+PWp-24}" y2="{y+9}" stroke="#1c2a35" stroke-width="1"/>')


def panel_line(y, txt):
    add(f'<text x="{px}" y="{y}" class="body-soft">{escape(txt)}</text>')


panel_head(140, 'What the numbers give')
rows = [
    ('Pillar gap', f'{PILLAR_GAP_CHAIRS} × {CHAIR:.2f} = {PILLAR_GAP:.2f} m'),
    ('Room width', f'13.95 pillar grid + 0.75 band ext. = {ROOM_W:.2f} m'),
    ('Stage', f'{STAGE_CHAIRS_W} × {STAGE_CHAIRS_D} chairs = {STAGE_W:.2f} × {STAGE_D:.2f} m'),
    ('Stage→band gap', f'{STAGE_BAND_GAP:.2f} m → band width ≈ {BAND_W + 1e-9:.2f} m'),
    ('Row pitch', f'{ROW_PITCH:.2f} m = {CHAIR:.2f} chair + {ROW_PITCH-CHAIR:.2f} person (guess)'),
    ('Stage→desk', f'{STAGE_TO_DESK_ROWS} rows × {ROW_PITCH:.2f} = {STAGE_TO_DESK:.2f} m'),
    ('Desk', f'{DESK_W:.2f} × {DESK_D:.2f} m · {SITTING_CHAIRS} sitting chairs behind'),
    ('Room depth', f'2.00 + 8.00 + 0.70 + 0.70 = {ROOM_D:.2f} m'),
    ('Ceiling', f'flat back {CEILING_H:.1f} m (guess); front dome peak ≈ {DOME_PEAK_H:.1f} m'),
]
y = 164
for k, v in rows:
    add(f'<text x="{px}" y="{y}" font-size="12.5" fill="#8fa3b3">{escape(k)}</text>')
    add(f'<text x="{px+150}" y="{y}" font-size="12.5" fill="#d4e0e8">{escape(v)}</text>')
    y += 23.5

panel_head(372, 'Seating — how I read it')
seating = [
    f'Pillar line sits {PILLAR_ROWS_FROM_STAGE} rows from stage front.',
    'Desk to stage: 1 row · 2 empty · pillars · 3 rows · 2 empty.',
    'Front: 3 | aisle 2 | 3 + pillar chair + 3 | aisle 2 | 3 + pillar chair + 3 | aisle 2 | 3.',
    'Desk row: left and centre aisle 2 · right side no aisle (6 together).',
    'Pillar-column chair on the 3 front rows only.',
    f'Chairs: 3×{CHAIRS_PER_FRONT_ROW} front + {CHAIRS_PER_DESK_ROW} desk + {SITTING_CHAIRS} sitting = {CHAIRS_TOTAL}.',
]
y = 398
for s in seating:
    panel_line(y, s)
    y += 23.5

panel_head(558, 'Legend')


def legend_item(col, row, icon_svg, label, label2=None):
    x0 = px + col * 304
    y0 = 572 + row * 26
    add(f'<g transform="translate({x0} {y0})">{icon_svg}</g>')
    add(f'<text x="{x0+33}" y="{y0+4}" font-size="12" fill="#d4e0e8">{escape(label)}</text>')
    if label2:
        add(f'<text x="{x0+33}" y="{y0+17}" font-size="10.5" fill="#8fa3b3">{escape(label2)}</text>')


ic_speaker = '<g transform="translate(10 0)"><circle r="11" fill="rgba(245,181,68,.1)" stroke="#f5b544" stroke-dasharray="3 2.5"/><rect x="-8" y="-5" width="16" height="10" rx="3" fill="#ff8c78"/><text x="0" y="3" text-anchor="middle" font-size="8" font-weight="700" fill="#26110d" font-family="Hack,monospace">L</text></g>'
ic_r = '<g transform="translate(10 0)"><rect x="-9" y="-5" width="18" height="10" rx="3" fill="#ff8c78"/><text x="0" y="3" text-anchor="middle" font-size="8" font-weight="700" fill="#26110d" font-family="Hack,monospace">R</text></g>'
ic_mon = '<g transform="translate(10 0)"><rect x="-10" y="-6" width="20" height="12" rx="3" fill="#ffb29f"/><text x="0" y="3" text-anchor="middle" font-size="7.5" font-weight="700" fill="#26110d" font-family="Hack,monospace">B1</text></g>'
ic_chair = '<g transform="translate(10 0)"><rect x="-7" y="-7" width="14" height="14" rx="3" fill="#ff8c78" fill-opacity=".45" stroke="#ff9c88"/></g>'
ic_wedge = '<g transform="translate(10 0)"><rect x="-10" y="-6" width="20" height="12" rx="3" fill="#ff8c78"/><text x="0" y="3" text-anchor="middle" font-size="7.5" font-weight="700" fill="#26110d" font-family="Hack,monospace">W1</text></g>'
ic_pillar = '<g transform="translate(10 0)"><rect x="-7" y="-7" width="14" height="14" rx="2" fill="#2a3945" stroke="#b7c6d1"/><text x="0" y="3" text-anchor="middle" font-size="7" font-weight="700" fill="#f1f6f9" font-family="Hack,monospace">P1</text></g>'
ic_led = '<g transform="translate(10 0)"><rect x="-11" y="-5" width="22" height="10" rx="2" fill="rgba(111,184,255,.18)" stroke="#6fb8ff"/></g>'
ic_desk = '<g transform="translate(10 0)"><rect x="-11" y="-6" width="22" height="12" rx="2" fill="rgba(79,214,184,.17)" stroke="#4fd6b8"/></g>'
ic_dx = '<g transform="translate(10 0)"><rect x="-10" y="-6" width="20" height="12" rx="3" fill="rgba(245,181,68,.16)" stroke="#f5b544"/><text x="0" y="2.7" text-anchor="middle" font-size="6.2" font-weight="700" fill="#f5cd83" font-family="Hack,monospace">DX</text></g>'
ic_ceiling = '<g transform="translate(10 0)"><line x1="-10" y1="-7" x2="10" y2="-7" stroke="#8fa3b3" stroke-width="2"/><path d="M 0 -4 L 0 6 M -3 3 L 0 6 L 3 3" stroke="#8fa3b3" stroke-width="1.4" fill="none"/></g>'
legend_item(0, 0, ic_speaker, 'Main L on cabinet ≈ 2 m up', 'Sub below on floor · surface not solid')
legend_item(1, 0, ic_mon, 'B1–B5 band boxes', 'B1 wedge · B3 bass · B2/B4/B5 same Pd type')
legend_item(0, 1, ic_wedge, 'W1 / W2 stage wedges', 'linked by cable · same DX168 Out 1')
legend_item(1, 1, ic_chair, 'Chair · padded seat + back', '0.50 × 0.50 m · metal frame · 81 total')
legend_item(0, 2, ic_r, 'Main R on side-room roof', '≈2 m up · 3 walls, no door · ceiling ≈2 m')
legend_item(1, 2, ic_pillar, 'Pillar · 0.75 m · stone')
legend_item(0, 3, ic_led, 'LED screen')
legend_item(1, 3, ic_desk, 'Tech desk · 1.80 × 0.70 m')
legend_item(0, 4, ic_dx, 'DX168 ≈ 2 m right of stage, near band', 'speaker feed: local + DX out (split unknown)')
legend_item(1, 4, ic_ceiling, f'Ceiling: back flat ≈ {CEILING_H:.1f} m (guess)', f'Front dome (chest lid): peak ≈ {DOME_PEAK_H:.1f} m')

panel_head(710, 'Audio maths — rough positions')
audio = [
    f'Mains ≈2.0 m up, ears 1.2 m → {ANG_MIN:.0f}–{ANG_MAX:.0f}° down; toe-in L ≈ {TOE_L:.0f}° in · R ≈ {TOE_R:.0f}° in.',
    f'Main L→desk ≈ {D_L_DESK:.1f} m · R ≈ {D_R_DESK:.1f} m → R +{LEVEL_R:.1f} dB by distance (equal boxes).',
    f'Sub under L: ≈ {SUB_DT_MS:.1f} ms delay by geometry; check phase by measurement.',
    f'Front row ≈ {D_L_FRONT:.1f} m from L → +{SPREAD_L:.1f} dB; near-left seat ≈ +{SPREAD_NEAR_LEFT:.1f} dB (distance only).',
    f'Ceiling: flat back {CEILING_H:.1f} m, dome +{DOME_RISE:.0f} m → ≈ {DOME_PEAK_H:.1f} m. Volume ≈ {round(ROOM_VOLUME_MIN, -1):,.0f}–{round(ROOM_VOLUME_MAX, -1):,.0f} m³ (front {DOME_SPAN_MIN:.0f}–{DOME_SPAN_MAX:.0f} m).',
    f'Modes: width {MODE_W:.1f} · length {MODE_L:.1f} Hz; height {MODE_H:.1f} Hz (flat) splits in the dome.',
    f'Curtains: {CURTAIN_AMP*100:.0f} cm sin({CURTAIN_K}t) → cloth ≈ flat (×{CURTAIN_AREA_RATIO:.3f}), ≈5 cm air gap; cuts mids/highs.',
    f'Power Dynamics 15" (PD415-type): {SPK_DISP_H}°×{SPK_DISP_V}°, {SPK_SENS} dB/W/m, {SPK_MAX_SPL} dB max → ±{SPK_HALF_W_DESK:.0f} m at desk.',
    'Bass is broad; stone keeps low-mid; padded chairs, carpet, curtains cut highs.',
]
y = 725
for s in audio:
    panel_line(y, s)
    y += 17.7

bx, by, bw, bh = px, 878, PXp + PWp - 24 - px, 226
add(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="10" fill="#0a131a" stroke="#243746"/>')
add(f'<text x="{bx+14}" y="{by+24}" class="panel-title">GUESSES TO CHECK</text>')
guesses = [
    'Tech desk at back wall: no seating rows behind it; 3 sitting chairs against wall (guess).',
    'Front rows: 3 | aisle 2 | 3 + pillar chair + 3 | aisle 2 | 3 + pillar chair + 3 | aisle 2 | 3.',
    'Desk row: left and centre aisles 2 slots; right gap no aisle, 6 together (count guess).',
    'Band depth 3.00 m (guess); band +0.75 m right; keyboard along right side.',
    'Mains ≈2.0 m up (L on cabinet, R on side-room roof); ear 1.20; sub 0.40; aim 2/3.',
    f'DX168 spot, side rooms, dome size, fold spacing and the {CEILING_H:.1f} m flat ceiling are guesses.',
    'Audio figures are guesses for Power Dynamics boxes; right 0.75 m strip has no chairs.',
]
y = by + 48
for g in guesses:
    add(f'<circle cx="{bx+18}" cy="{y-4}" r="2.2" fill="#f5b544"/>')
    add(f'<text x="{bx+28}" y="{y}" class="body-soft">{escape(g)}</text>')
    y += 24.5

add(f'<text x="{PXp+24}" y="1130" font-size="10.5" fill="#637584" font-family="Hack,JetBrains Mono,DejaVu Sans Mono,monospace">Room facts + Pd specs · 29 Dec · adjust docs/src/floorplan.py and run it again</text>')
add('</svg></body></html>')

html_path = DOCS / 'floorplan.html'
html_path.write_text('\n'.join(out), encoding='utf-8')

# render PNG with headless Chrome if available
png_path = DOCS / 'floorplan.png'
chrome = os.environ.get('CHROME') or '/home/samuel/.local/bin/google-chrome'
if not Path(chrome).exists():
    chrome = shutil.which('google-chrome') or shutil.which('chromium') or shutil.which('chromium-browser')
if chrome:
    with tempfile.TemporaryDirectory(prefix='floorplan-chrome-') as profile:
        subprocess.run([
            chrome, '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars',
            '--force-device-scale-factor=1', f'--user-data-dir={profile}',
            '--window-size=1700,1160', '--virtual-time-budget=2500',
            f'--screenshot={png_path}', html_path.as_uri(),
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)
    print(f'wrote {html_path} and {png_path}')
else:
    print(f'wrote {html_path}; Chrome not found, PNG not updated')
