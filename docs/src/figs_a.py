"""Figures for the cover, basics and channel-strip chapters."""
import math
from figlib import *


def cover_art():
    b = []
    # faint grid
    for x in range(0, 1001, 50):
        b.append(line(x, 0, x, 660, stroke=DARK_GRID, sw=1))
    for y in range(0, 661, 50):
        b.append(line(0, y, 1000, y, stroke=DARK_GRID, sw=1))
    # waveform ribbon coming in from the left
    for amp, col, sw, op in ((95, TEAL, 3, 0.35), (72, TEAL_L, 4, 0.8), (48, AMBER_L, 3, 0.9)):
        b.append(path(wave(0, 610, 330, amp, 2.6, -0.1), stroke=col, sw=sw, opacity=op))
    # little measurement ticks along the incoming signal
    for i, x in enumerate(range(40, 600, 40)):
        b.append(line(x, 520 + (i % 2) * 6, x, 536, stroke=DARK_MUT, sw=1.2, opacity=0.6))
    b.append(txt(38, 562, 'INCOMING SIGNAL  ·  20 Hz — 20 kHz', size=15, fill=DARK_MUT, font=MONO, ls='1.5'))
    # desk fader strips
    b.append(rect(598, 188, 132, 286, fill='#132529', stroke=DARK_MUT, sw=1.2, rx=16, opacity=0.96))
    for i, (tx, knob) in enumerate(((622, 300), (664, 248), (706, 336))):
        b.append(line(tx, 214, tx, 448, stroke='#2C4447', sw=3))
        b.append(rect(tx - 13, knob, 26, 12, fill=AMBER_L if i == 1 else TEAL_L, rx=5))
        b.append(circle(tx, 214, 4, fill=DARK_MUT))
        b.append(circle(tx, 448, 4, fill=DARK_MUT))
    b.append(txt(664, 496, 'SQ5', size=22, fill=WHITE, font=DISP, anchor='middle', ls='1'))
    # split into room and stream
    b.append(path('M 730 330 C 790 330 790 180 860 180', stroke=AMBER_L, sw=5))
    b.append(path('M 730 330 C 790 330 790 480 860 480', stroke=TEAL_L, sw=5))
    # speaker icon (room)
    b.append(rect(862, 132, 82, 96, fill='none', stroke=AMBER_L, sw=4, rx=10))
    b.append(circle(903, 164, 13, fill='none', stroke=AMBER_L, sw=4))
    b.append(circle(903, 202, 24, fill='none', stroke=AMBER_L, sw=4))
    for r in (44, 62, 80):
        b.append(path(f'M {790 + r} 180 A {r} {r} 0 0 0 {790 + r} 180.1', stroke='none', sw=0))
    for r in (26, 42, 58):
        b.append(f'<path d="M 790 180" />')
    for r, op in ((24, 0.7), (42, 0.45), (60, 0.25)):
        b.append(f'<path d="M {762} {180 - r} A {r} {r} 0 0 1 {762} {180 + r}" fill="none" stroke="{AMBER_L}" stroke-width="3" opacity="{op}"/>')
    b.append(txt(903, 266, 'ROOM', size=25, fill=AMBER_L, font=DISP, anchor='middle', ls='1'))
    b.append(txt(903, 288, 'speakers + air', size=15, fill=DARK_MUT, font=MONO, anchor='middle'))
    # screen / play icon (stream)
    b.append(rect(862, 428, 86, 70, fill='none', stroke=TEAL_L, sw=4, rx=10))
    b.append(f'<polygon points="895,448 895,478 921,463" fill="{TEAL_L}"/>')
    b.append(rect(862, 512, 86, 8, fill=TEAL_L, rx=4, opacity=0.6))
    b.append(txt(905, 560, 'STREAM', size=25, fill=TEAL_L, font=DISP, anchor='middle', ls='1'))
    b.append(txt(905, 582, 'phone + headphones', size=15, fill=DARK_MUT, font=MONO, anchor='middle'))
    # signal ticks on the split
    for y in (200, 220, 240, 260):
        b.append(circle(790 + (y - 200) * 0.25, y, 2.2, fill=AMBER_L, opacity=0.6))
    for y in (420, 440, 460, 480):
        b.append(circle(790 + (480 - y) * 0.25, y, 2.2, fill=TEAL_L, opacity=0.6))
    return fig(1000, 640, ''.join(b))


def desk_overview():
    b = []
    # input boxes
    inputs = [
        (36, 'WIRELESS  ·  LOCAL 1–8', ['Ch 1–4  HH1 · LEAD · ANN MC · PASTOR', 'Ch 17–20  W1 · W2 · W3 · W4'], TEAL),
        (142, 'STAGE BOX  ·  DX168', ['SLink 1–11  →  Ch 5–15', 'Drums · bass · keys · BVs · congas'], AMBER),
        (248, 'DESK  ·  LOCAL 16', ['Ch 16  LAPTOP', 'ST1–ST3 and USB: spare / playback'], VIOLET),
    ]
    for y, title, rows, col in inputs:
        b.append(rect(0, y, 248, 88, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
        b.append(rect(0, y, 7, 88, fill=col, rx=3))
        b.append(txt(20, y + 27, title, size=15, fill=col, font=MONO, weight='700', ls='0.8'))
        b.append(lines(20, y + 51, rows, size=15.5, lh=21, fill=INK))
        b.append(arrow(252, y + 44, 300, y + 44, stroke=col, sw=2))
    b.append(rect(0, 354, 248, 62, fill='none', stroke=LINE, sw=1.2, rx=12, dash='5 5'))
    b.append(txt(20, 380, 'SPARE', size=15, fill=MUT, font=MONO, weight='700', ls='0.8'))
    b.append(txt(20, 402, 'Ch 21–40: no input patched', size=15.5, fill=MUT))
    b.append(arrow(252, 385, 300, 385, stroke=LINE, sw=2, dash='5 5'))

    # SQ5 panel
    b.append(rect(300, 20, 372, 562, fill=INK, rx=22))
    b.append(txt(326, 58, 'ALLEN & HEATH SQ5', size=19, fill=WHITE, font=DISP, ls='0.6'))
    b.append(txt(326, 80, '96 kHz  ·  48 input channels', size=14, fill=DARK_MUT, font=MONO))
    # channel strip chain inside
    b.append(txt(326, 118, 'EVERY INPUT CHANNEL', size=14, fill=TEAL_L, font=MONO, weight='700', ls='1'))
    stages = ['PREAMP', 'HPF', 'GATE', 'PEQ', 'COMP', 'FADER', 'SENDS']
    sx = 322
    for i, s in enumerate(stages):
        w = 40
        b.append(rect(sx, 132, w, 62, fill='#1E3438', stroke=TEAL_L if i in (0, 5, 6) else '#355055', sw=1.2, rx=7))
        b.append(txt(sx + w / 2, 167, s, size=10.5, fill=WHITE, font=MONO, weight='700', anchor='middle'))
        if i < len(stages) - 1:
            b.append(arrow(sx + w + 1, 163, sx + w + 8, 163, stroke=TEAL_L, sw=1.4, head=5))
        sx += 49
    b.append(txt(326, 216, 'Gain stage  →  filter  →  dynamics  →  tone  →  level  →  routing', size=13.5, fill=DARK_MUT, font=MONO))
    # arrow down to buses
    b.append(arrow(486, 232, 486, 262, stroke=AMBER_L, sw=2.5, head=9))
    b.append(txt(326, 288, 'BUSES  ·  WHERE THE SIGNAL GOES NEXT', size=14, fill=AMBER_L, font=MONO, weight='700', ls='1'))
    buses = [
        ('MAIN LR', 'stereo house mix', TEAL_L),
        ('MIXES 1–12', 'aux (mono/stereo) or group', VIOLET),
        ('MATRICES 1–3', 'made from LR and mixes', AMBER_L),
        ('FX 1–8', 'send → effect → return', CORAL_L),
    ]
    for i, (name, desc, col) in enumerate(buses):
        y = 304 + i * 64
        b.append(rect(322, y, 328, 52, fill='#182D31', stroke=col, sw=1.2, rx=10))
        b.append(circle(344, y + 26, 6, fill=col))
        b.append(txt(364, y + 22, name, size=15.5, fill=WHITE, font=MONO, weight='700'))
        b.append(txt(364, y + 41, desc, size=14, fill=DARK_MUT))
        # output stub
        b.append(arrow(650, y + 26, 692, y + 26, stroke=col, sw=2, head=7))
    b.append(txt(486, 566, 'One source can take several roads at once.', size=14.5, fill=DARK_MUT, font=MONO, anchor='middle'))

    # outputs
    outs = [
        (48, 'HOUSE  ·  MAIN LR', ['DX168 Out 5/6  +  AES L/R', 'House speakers'], ['Local 10  →  EV Q44 subwoofer'], TEAL),
        (200, 'STAGE  ·  MIXES', ['DX168 Out 1  →  stage monitors', 'DX168 Out 2 + Local 3  →  band speakers'], [], AMBER),
        (324, 'STREAM  ·  MATRIX 2', ['A/B jack  →  ATEM Mic 1  →  YouTube', 'Laptop 1 (OBS): backup + check'], ['Studio mono aux  →  STREAM (trim mix)'], AMBER_L),
        (472, 'STUDIO  ·  MONO AUX', ['Local 8  →  Studio output', 'Feeds the STREAM matrix only'], [], VIOLET),
    ]
    for y, title, rows, rows2, col in outs:
        h = 98 if rows2 else 78
        b.append(rect(692, y, 308, h, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
        b.append(rect(692, y, 7, h, fill=col, rx=3))
        b.append(txt(712, y + 27, title, size=14.5, fill=INK if col != AMBER_L else '#8A5A08', font=MONO, weight='700', ls='0.6'))
        b.append(lines(712, y + 50, rows + rows2, size=15, lh=21, fill=INK if rows2 else MUT))
    return fig(1000, 598, ''.join(b))


def sound_basics():
    b = []
    panels = [(0, 'A · LOUDNESS', 'Amplitude = how far the air moves'), (340, 'B · PITCH', 'Frequency = cycles per second'), (680, 'C · TONE', 'Harmonics = the shape of the wave')]
    for x, title, sub in panels:
        b.append(rect(x, 0, 304, 346, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
        b.append(txt(x + 20, 30, title, size=16, fill=INK, font=MONO, weight='700', ls='0.8'))
        b.append(txt(x + 20, 51, sub, size=15, fill=MUT))
        b.append(line(x + 22, 180, x + 282, 180, stroke=LINE, sw=1, dash='3 4'))
    # A loud vs quiet
    b.append(path(wave(24, 280, 145, 62, 2.0), stroke=AMBER, sw=4))
    b.append(path(wave(24, 280, 238, 22, 2.0), stroke=TEAL, sw=4))
    b.append(txt(20, 72, 'LOUD — tall wave', size=14, fill=AMBER, font=MONO, weight='700'))
    b.append(txt(20, 306, 'QUIET — short wave', size=14, fill=TEAL, font=MONO, weight='700'))
    # amplitude bracket
    b.append(line(34, 82, 34, 208, stroke=MUT, sw=1.2))
    b.append(line(29, 82, 39, 82, stroke=MUT, sw=1.2))
    b.append(line(29, 208, 39, 208, stroke=MUT, sw=1.2))
    # B pitch
    b.append(path(wave(362, 616, 140, 42, 1.6), stroke=TEAL, sw=4))
    b.append(path(wave(362, 616, 236, 42, 6.4), stroke=AMBER, sw=4))
    b.append(txt(360, 72, 'LOW — 1.6 cycles', size=14, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(622, 306, 'HIGH — 6.4 cycles', size=14, fill=AMBER, font=MONO, weight='700', anchor='end'))
    # C tone
    b.append(path(wave(702, 956, 142, 50, 2.2), stroke=TEAL, sw=4))
    b.append(path(composite_wave(702, 956, 236, 62, 3.2), stroke=AMBER, sw=3.5))
    b.append(txt(700, 72, 'PURE TONE — smooth', size=14, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(700, 306, 'VOICE / INSTRUMENT — jagged', size=14, fill=AMBER, font=MONO, weight='700'))
    return fig(1000, 346, ''.join(b))


def db_ladder():
    b = []
    x0, x1 = 70, 950
    def rx(v):
        return x0 + (v + 24) / 48 * (x1 - x0)
    b.append(txt(70, 24, 'RELATIVE CHANGE (dB)  —  a ratio, not a fixed level', size=17, fill=INK, font=MONO, weight='700', ls='1'))
    b.append(line(x0, 108, x1, 108, stroke=INK, sw=2))
    for v in range(-24, 25, 6):
        x = rx(v)
        b.append(line(x, 108, x, 118, stroke=INK, sw=1.4))
        b.append(txt(x, 138, f'{v:+d}' if v else '0', size=15, fill=MUT, font=MONO, anchor='middle'))
    marks_top = [(6, 'double voltage', AMBER), (10, 'sounds twice as loud', AMBER), (20, 'ten times voltage', AMBER)]
    marks_bot = [(-6, 'half voltage', TEAL), (-10, 'sounds half as loud', TEAL), (-20, 'one tenth voltage', TEAL)]
    for v, lab, col in marks_top:
        x = rx(v)
        b.append(circle(x, 108, 6, fill=col))
        b.append(line(x, 102, x, 78 if v != 10 else 62, stroke=col, sw=1.6))
        b.append(txt(x, 72 if v != 10 else 56, lab, size=15, fill=col, font=MONO, anchor='middle', weight='700'))
    for v, lab, col in marks_bot:
        x = rx(v)
        b.append(circle(x, 108, 6, fill=col))
        b.append(line(x, 114, x, 160 if v != -10 else 180, stroke=col, sw=1.6))
        b.append(txt(x, 176 if v != -10 else 196, lab, size=15, fill=col, font=MONO, anchor='middle', weight='700'))

    # analogue bar
    def ay(v):
        return 430 - (v + 60) / 82 * 230
    b.append(rect(70, 224, 300, 206, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
    b.append(txt(90, 254, 'ANALOGUE  ·  dBu (voltage)', size=15, fill=INK, font=MONO, weight='700'))
    bx = 108
    b.append(rect(bx, 270, 42, 142, fill='#E2E8E2', rx=5))
    # shade from -60 to +22
    b.append(rect(bx + 6, 270 + 142 * (1 - (22 + 60) / 82), 30, 142 * (60 + 22) / 82, fill=TEAL_PALE, rx=2))
    for v, lab in ((-50, 'mic'), (-10, 'consumer line'), (4, 'PRO LINE  +4 dBu'), (22, 'max +22 dBu')):
        y = 270 + 142 * (1 - (v + 60) / 82)
        b.append(line(bx + 50, y, bx + 64, y, stroke=TEAL, sw=1.6))
        b.append(txt(bx + 72, y + 5, lab, size=15, fill=INK if v == 4 else MUT, font=MONO, weight='700' if v == 4 else '400'))
        if v == 4:
            b.append(line(bx, y, bx + 42, y, stroke=TEAL, sw=2.5))
    b.append(txt(90, 451, 'SQ5 A/B jack lives here: +4 dBu nominal.', size=14.5, fill=MUT))

    # digital bar
    def dy(v):
        return 430 - (v + 60) / 60 * 142
    b.append(rect(560, 224, 350, 206, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
    b.append(txt(580, 254, 'DIGITAL  ·  dBFS (full scale)', size=15, fill=INK, font=MONO, weight='700'))
    dx = 598
    b.append(rect(dx, 270, 42, 142, fill='#E2E8E2', rx=5))
    b.append(rect(dx + 6, dy(-18), 30, dy(-60) - dy(-18), fill=TEAL_PALE, rx=2))
    b.append(rect(dx + 6, dy(-10), 30, dy(-18) - dy(-10), fill=AMBER_PALE, rx=2))
    b.append(rect(dx + 6, dy(0), 30, dy(-10) - dy(0), fill=CORAL_PALE, rx=2))
    for v, lab, col in ((-18, '−18 dBFS  average', MUT), (-10, '−10 dBFS  peaks start', '#8A5A08'), (0, '0 dBFS  HARD CEILING', CORAL)):
        y = dy(v)
        b.append(line(dx + 50, y, dx + 64, y, stroke=col, sw=1.6))
        b.append(txt(dx + 72, y + 5, lab, size=15, fill=col, font=MONO, weight='700' if v == 0 else '400'))
    b.append(txt(580, 451, 'Digital values are negative. 0 dBFS is the top.', size=14.5, fill=MUT))

    # bridge note
    b.append(txt(465, 310, 'Different', size=18, fill=INK, font=SERIF, weight='italic', anchor='middle'))
    b.append(txt(465, 332, 'units.', size=18, fill=INK, font=SERIF, weight='italic', anchor='middle'))
    b.append(txt(465, 366, 'dBu ≠ dBFS', size=14, fill=MUT, font=MONO, weight='700', anchor='middle'))
    return fig(1000, 470, ''.join(b))


def freq_map():
    b = []
    x0, x1 = 150, 960
    fmin, fmax = 20, 20000
    zones = [(20, 60, 'SUB', '#D9E6E1', INK), (60, 250, 'BASS', '#C8DDD8', INK), (250, 500, 'LOW MID', '#E9DFC9', INK),
             (500, 2000, 'MID', '#F1DDBB', INK), (2000, 5000, 'PRESENCE', '#F2C9B9', INK), (5000, 10000, 'BRIGHT', '#EFB39F', INK),
             (10000, 20000, 'AIR', '#E7A08C', INK)]
    yzone = 28
    for a, c, lab, fill, tc in zones:
        xa, xb = logx(a, fmin, fmax, x0, x1), logx(c, fmin, fmax, x0, x1)
        b.append(rect(xa, yzone, xb - xa, 44, fill=fill, rx=3))
        if (xb - xa) > 52:
            b.append(txt((xa + xb) / 2, yzone + 28, lab, size=14.5, fill=tc, font=MONO, weight='700', anchor='middle', ls='0.4'))
        else:
            b.append(txt((xa + xb) / 2, yzone - 8, lab, size=14, fill=MUT, font=MONO, anchor='middle', weight='700'))
    b.append(txt(x0, 16, 'FREQUENCY  ·  Hz', size=15, fill=MUT, font=MONO, weight='700', ls='0.8'))
    for f in (50, 100, 200, 500, 1000, 2000, 5000, 10000):
        x = logx(f, fmin, fmax, x0, x1)
        b.append(line(x, 86, x, 352, stroke=LINE, sw=1, dash='2 5'))
    rows = [
        ('KICK', 35, 110, 50, 85, AMBER, 96),
        ('BASS', 32, 300, 45, 200, TEAL, 128),
        ('CONGA / TOMS', 65, 350, 90, 240, AMBER, 160),
        ('KEYS / PIANO', 28, 5000, 80, 4000, VIOLET, 192),
        ('MALE VOCAL', 90, 8000, 110, 4500, CORAL, 224),
        ('FEMALE VOCAL', 170, 10000, 220, 6500, CORAL, 256),
        ('SNARE', 140, 7000, 160, 5000, AMBER, 288),
        ('CYMBALS', 2500, 16000, 4000, 14000, TEAL, 320),
    ]
    for name, lo, hi, clo, chi, col, y in rows:
        b.append(txt(x0 - 16, y + 5, name, size=14.5, fill=INK, font=MONO, weight='700', anchor='end'))
        xa, xb = logx(lo, fmin, fmax, x0, x1), logx(hi, fmin, fmax, x0, x1)
        xc, xd = logx(clo, fmin, fmax, x0, x1), logx(chi, fmin, fmax, x0, x1)
        b.append(rect(xa, y - 7, xb - xa, 14, fill=col, rx=7, opacity=0.26))
        b.append(rect(xc, y - 7, max(xd - xc, 8), 14, fill=col, rx=7, opacity=0.9))
    b.append(freq_axis(x0, x1, 352, fmin, fmax, size=15))
    labels = [
        (40, 'weight', TEAL, 396), (350, 'boxy · muddy', '#8A5A08', 396), (2800, 'clarity', CORAL, 396), (13000, 'sparkle · air', TEAL, 396),
        (120, 'warmth', TEAL, 416), (900, 'honky · nasal', '#8A5A08', 416), (5800, 'sibilance · harsh', CORAL, 416),
    ]
    for f, lab, col, ly in labels:
        x = logx(f, fmin, fmax, x0, x1)
        x = max(min(x, x1 - 55), x0 + 55)
        b.append(txt(x, ly, lab, size=14.2, fill=col, font=MONO, anchor='middle'))
    return fig(1000, 434, ''.join(b))


def stereo_phase():
    b = []
    b.append(rect(0, 0, 500, 382, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 32, 'PHASE  ·  do the waves line up?', size=15.5, fill=INK, font=MONO, weight='700', ls='0.6'))
    b.append(txt(22, 62, 'IN PHASE — left and right push together. The sound adds.', size=15, fill=MUT))
    b.append(line(24, 88, 476, 88, stroke=LINE, sw=1, dash='3 4'))
    b.append(path(wave(24, 476, 132, 42, 2.4), stroke=TEAL, sw=4))
    b.append(path(wave(24, 476, 132, 42, 2.4), stroke=AMBER_L, sw=1.8, dash='10 7'))
    b.append(txt(26, 202, 'LEFT', size=13.5, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(82, 202, 'RIGHT', size=13.5, fill='#9A6A10', font=MONO, weight='700'))
    b.append(rect(0, 222, 500, 160, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 254, 'OUT OF PHASE — left and right push opposite ways. Low end cancels.', size=15, fill=MUT))
    b.append(line(24, 280, 476, 280, stroke=LINE, sw=1, dash='3 4'))
    b.append(path(wave(24, 476, 318, 34, 2.4), stroke=TEAL, sw=4))
    b.append(path(wave(24, 476, 318, 34, 2.4, phase=0.5), stroke=AMBER_L, sw=2, dash='10 7'))
    # correlation meter
    b.append(rect(530, 0, 470, 382, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(552, 32, 'CORRELATION  ·  how similar are L and R?', size=15.5, fill=INK, font=MONO, weight='700', ls='0.6'))
    mx0, mx1, my = 570, 962, 134
    def cx(v):
        return mx0 + (v + 1) / 2 * (mx1 - mx0)
    zones = [(-1, -0.4, '#E8B9AC'), (-0.4, 0.4, '#DDE4DC'), (0.4, 0.9, '#CFE2DB'), (0.9, 1.0, '#B6D6CD')]
    for a, c, fill in zones:
        b.append(rect(cx(a), my - 18, cx(c) - cx(a), 36, fill=fill))
    b.append(txt(mx0, my + 48, '−1', size=15, fill=MUT, font=MONO))
    b.append(txt((mx0 + mx1) / 2, my + 48, '0', size=15, fill=MUT, font=MONO, anchor='middle'))
    b.append(txt(mx1, my + 48, '+1', size=15, fill=MUT, font=MONO, anchor='end'))
    b.append(txt(cx(-0.7), my + 76, 'thin / cancels', size=14, fill=CORAL, font=MONO, anchor='middle'))
    b.append(txt(cx(0), my + 76, 'independent', size=14, fill=MUT, font=MONO, anchor='middle'))
    b.append(txt(cx(0.95), my + 76, 'identical', size=14, fill=TEAL, font=MONO, anchor='middle', weight='700'))
    x = cx(0.997)
    b.append(line(x, my - 36, x, my + 22, stroke=CORAL, sw=3))
    b.append(f'<polygon points="{fmt(x)},{my - 20} {fmt(x - 8)},{my - 38} {fmt(x + 8)},{my - 38}" fill="{CORAL}"/>')
    b.append(txt(x - 10, my - 48, '27 Dec median +0.997', size=15.5, fill=CORAL, font=MONO, weight='700', anchor='end'))
    b.append(txt(552, 256, '6,126 of 9,053 seconds sat above +0.995.', size=15.5, fill=INK))
    b.append(txt(552, 278, 'Speech measured +1.000: the same signal in both ears.', size=15.5, fill=INK))
    # side/mid bar
    b.append(txt(552, 318, 'SIDE LEVEL BELOW MID', size=13.5, fill=MUT, font=MONO, weight='700', ls='0.6'))
    b.append(rect(552, 330, 396, 18, fill='#DDE4DC', rx=9))
    b.append(rect(552, 330, 396 * (28.2 / 32), 18, fill=TEAL, rx=9))
    b.append(line(552 + 396 * (28.2 / 32), 326, 552 + 396 * (28.2 / 32), 354, stroke=CORAL, sw=2))
    b.append(txt(552, 372, '0 dB', size=13, fill=MUT, font=MONO))
    b.append(txt(948, 372, '−32', size=13, fill=MUT, font=MONO, anchor='end'))
    b.append(txt(888, 344, '−28.2 dB below mid', size=12.5, fill=WHITE, font=MONO, weight='700', anchor='end'))
    return fig(1000, 386, ''.join(b))


def channel_strip():
    b = []
    blocks = [
        ('01', 'PREAMP', ['Gain · 48V', 'Polarity', 'Trim'], TEAL),
        ('02', 'HPF', ['Cut rumble', '20 Hz – 2 kHz', '12 / 18 / 24', 'dB per octave'], TEAL),
        ('03', 'GATE', ['Mute below', 'a threshold', 'Mostly drums'], AMBER),
        ('04', 'PEQ', ['4 bands', 'Freq · gain', 'Width (Q)', '±15 dB'], VIOLET),
        ('05', 'COMP', ['Control peaks', 'down by itself', 'Threshold', 'Ratio + gain'], CORAL),
        ('06', 'FADER', ['Channel level', '0 dB = unity', 'Pan · mute'], TEAL),
        ('07', 'SENDS', ['Copies to LR,', 'mixes and FX', 'Pre-fader or', 'post-fader'], TEAL),
    ]
    w, gap, x0, y = 130, 10, 8, 72
    for i, (num, title, rows, col) in enumerate(blocks):
        x = x0 + i * (w + gap)
        b.append(rect(x, y, w, 184, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
        b.append(rect(x, y, w, 7, fill=col, rx=3))
        b.append(txt(x + 12, y + 33, num, size=14, fill=col, font=MONO, weight='700'))
        b.append(txt(x + 12, y + 71, title, size=20, fill=INK, font=DISP))
        b.append(lines(x + 12, y + 100, rows, size=12.4, lh=19.5, fill=MUT))
        if i < len(blocks) - 1:
            b.append(arrow(x + w + 1, y + 92, x + w + gap - 1, y + 92, stroke=INK, sw=1.6, head=6))
    b.append(txt(8, 32, 'ONE INPUT CHANNEL  ·  SIGNAL FLOWS LEFT TO RIGHT', size=16, fill=INK, font=MONO, weight='700', ls='1'))
    b.append(txt(8, 53, 'Every wired mic, wireless receiver, laptop and stage-box input uses this same strip.', size=15, fill=MUT))
    b.append(line(8, 282, 992, 282, stroke=LINE, sw=1))
    b.append(txt(8, 307, 'Also in the strip: INSERT (optional rack effect, after Gate) and DELAY (after Compressor, up to 341 ms).', size=14.5, fill=MUT))
    b.append(txt(8, 328, 'Sends can tap off at different points. Studio uses post-fader sends: move the channel fader, and its Studio level moves too.', size=14.5, fill=MUT))
    return fig(1000, 340, ''.join(b))


def gain_stage():
    b = []
    blocks = [
        ('SOUND', ['mic, pickup', 'or line source'], 2, TEAL),
        ('PREAMP', ['Gain, 48V,', 'pad or trim'], 3, TEAL),
        ('CHANNEL', ['HPF, gate,', 'EQ, comp'], 3, VIOLET),
        ('FADER + BUS', ['channel fader,', 'sends, mix master'], 3, VIOLET),
        ('OUTPUT', ['socket, matrix,', 'A/B jack'], 3, AMBER),
        ('ATEM', ['its own input', 'gain and fader'], 4, CORAL),
    ]
    w, gap, x0, y = 150, 14, 15, 68
    for i, (title, rows, fill, col) in enumerate(blocks):
        x = x0 + i * (w + gap)
        b.append(rect(x, y, w, 128, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
        b.append(rect(x, y, 6, 128, fill=col, rx=3))
        b.append(txt(x + 20, y + 36, title, size=19, fill=INK, font=DISP))
        b.append(lines(x + 20, y + 66, rows, size=14.8, lh=21, fill=MUT))
        for s in range(6):
            sx = x + 20 + s * 18
            on = s < fill
            segcol = col if s < 3 else (AMBER if s == 3 else CORAL)
            b.append(rect(sx, y + 148, 13, 22, fill=segcol if on else '#DCE2DA', rx=3, opacity=1 if on else 0.8))
        if i < len(blocks) - 1:
            b.append(arrow(x + w + 1, y + 64, x + w + gap - 2, y + 64, stroke=INK, sw=1.8, head=7))
    b.append(rect(15, 286, 964, 54, fill=TEAL_PALE, rx=10))
    b.append(txt(38, 319, 'GAIN STAGING = keep every stage in its sweet spot.', size=16.5, fill=INK, font=MONO, weight='700'))
    b.append(txt(980, 319, 'Clean signal. Room below 0 dBFS.', size=15, fill=INK, anchor='end'))
    b.append(txt(15, 369, 'Too weak → hiss and noise.', size=15, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(985, 369, 'Too hot → distortion; no later fader can fix it.', size=15, fill=CORAL, font=MONO, weight='700', anchor='end'))
    return fig(1000, 384, ''.join(b))


def hpf_fig():
    b = []
    x0, x1, yt, yb = 76, 958, 52, 286
    fmin, fmax, ymax, ymin = 20, 20000, 15, -30
    def yv(v):
        return yt + (ymax - v) / (ymax - ymin) * (yb - yt)
    b.append(rect(x0, yt, x1 - x0, yb - yt, fill=PAPER2, stroke=LINE, sw=1.2, rx=10))
    for v in (12, 0, -12, -24):
        b.append(line(x0, yv(v), x1, yv(v), stroke=LINE if v else INK, sw=1 if v else 1.4, dash=None if v == 0 else '3 5'))
        b.append(txt(x0 - 10, yv(v) + 5, f'{v:+d}' if v else '0 dB', size=14.5, fill=MUT, font=MONO, anchor='end'))
    b.append(txt(22, 30, 'RESPONSE  ·  dB', size=14, fill=MUT, font=MONO, weight='700'))
    x192 = logx(192, fmin, fmax, x0, x1)
    b.append(rect(x0, yt, x192 - x0, yb - yt, fill='#F4D8D0', opacity=0.42, rx=8))
    b.append(path(curve(lambda f: hpf_db(f, 80, 2), fmin, fmax, x0, x1, ymax, ymin, yt, yb), stroke=TEAL, sw=3.5))
    b.append(path(curve(lambda f: hpf_db(f, 192, 2), fmin, fmax, x0, x1, ymax, ymin, yt, yb), stroke=CORAL, sw=3, dash='9 6'))
    b.append(path(curve(lambda f: bell_db(f, 58, 10.3, 0.7), fmin, fmax, x0, x1, ymax, ymin, yt, yb, fmin_plot=24), stroke=AMBER, sw=3.5))
    b.append(path(curve(lambda f: hpf_db(f, 192, 2) + bell_db(f, 58, 10.3, 0.7), fmin, fmax, x0, x1, ymax, ymin, yt, yb, fmin_plot=20), stroke=INK, sw=1.6, dash='2 4'))
    x58 = logx(58, fmin, fmax, x0, x1)
    b.append(line(x58, yt, x58, yb, stroke=CORAL, sw=1, dash='2 5'))
    b.append(line(x192, yt, x192, yb, stroke=CORAL, sw=1, dash='2 5'))
    b.append(freq_axis(x0, x1, yb, fmin, fmax, size=14.5))
    b.append(circle(x58 + 8, yv(10.3), 5, fill=AMBER))
    b.append(txt(x58 + 18, yv(10.3) - 8, 'Conga boost: +10.3 dB at 58 Hz', size=15.5, fill='#8A5A08', font=MONO, weight='700'))
    b.append(circle(x192, yv(-3), 5, fill=CORAL))
    b.append(txt(x192 + 16, yv(-10) + 5, 'HPF 192 Hz', size=15, fill=CORAL, font=MONO, weight='700'))
    b.append(txt(logx(600, fmin, fmax, x0, x1), yv(5), 'HPF 80 Hz', size=15, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(x0, 336, 'At 58 Hz, a 192 Hz 12 dB/oct HPF cuts about 42 dB. The +10 dB boost cannot fill that hole.', size=15, fill=INK, font=MONO, weight='700'))
    b.append(txt(x0, 360, 'Dotted line = the combined result: almost no bass, with extra gain still hitting the channel.', size=14, fill=MUT))
    return fig(1000, 374, ''.join(b))


def eq_anatomy():
    b = []
    panels = [(0, 'A · FREQUENCY', 'Where the bell sits (Hz)'), (340, 'B · GAIN', 'Turn it up or cut it down (dB)'), (680, 'C · WIDTH (Q)', 'How many frequencies move with it')]
    for x, title, sub in panels:
        b.append(rect(x, 0, 304, 360, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
        b.append(txt(x + 20, 30, title, size=15.5, fill=INK, font=MONO, weight='700', ls='0.7'))
        b.append(txt(x + 20, 51, sub, size=14.5, fill=MUT))
        px0, px1, yt, yb = x + 24, x + 282, 86, 290
        for v in (9, 0, -9):
            yy = yt + (9 - v) / 18 * (yb - yt)
            b.append(line(px0, yy, px1, yy, stroke=INK if v == 0 else LINE, sw=1.2 if v else 1.4, dash=None if v == 0 else '3 5'))
        b.append(txt(px0 - 4, yt + 5, '+9', size=12.5, fill=MUT, font=MONO))
        b.append(txt(px0 - 4, yb + 4, '−9', size=12.5, fill=MUT, font=MONO))
        b.append(txt(px1, yb + 24, '10k', size=12.5, fill=MUT, font=MONO, anchor='end'))
        b.append(txt((px0 + px1) / 2, yb + 24, '1k', size=12.5, fill=MUT, font=MONO, anchor='middle'))
        b.append(txt(px0, yb + 24, '20', size=12.5, fill=MUT, font=MONO))
    def mini_curve(x, fc, gain, w, col, sw=3.5, dash=None, fmin_plot=20, fmax_plot=20000):
        px0, px1, yt, yb = x + 24, x + 282, 86, 290
        return path(curve(lambda f: bell_db(f, fc, gain, w), 20, 20000, px0, px1, 9, -9, yt, yb, fmin_plot=fmin_plot), stroke=col, sw=sw, dash=dash)
    # panel A
    b.append(mini_curve(0, 250, 9, 0.55, TEAL, 3, opacity=0.45) if False else mini_curve(0, 250, 9, 0.55, TEAL, 3))
    b.append(mini_curve(0, 1000, 9, 0.55, AMBER, 3.5))
    b.append(mini_curve(0, 4000, 9, 0.55, CORAL, 3))
    b.append(txt(28, 236, '250 Hz', size=13.5, fill=TEAL, font=MONO)); b.append(txt(154, 236, '1 kHz', size=13.5, fill='#8A5A08', font=MONO)); b.append(txt(286, 236, '4 kHz', size=13.5, fill=CORAL, font=MONO, anchor='end'))
    # panel B
    b.append(mini_curve(340, 1000, 9, 0.6, AMBER, 3.5))
    b.append(mini_curve(340, 1000, -9, 0.6, CORAL, 3.5))
    b.append(txt(364, 124, 'BOOST', size=13.5, fill='#8A5A08', font=MONO, weight='700'))
    b.append(txt(640, 300, 'CUT', size=13.5, fill=CORAL, font=MONO, weight='700', anchor='end'))
    # panel C
    b.append(mini_curve(680, 1000, 9, 1.2, TEAL, 3.5))
    b.append(mini_curve(680, 1000, 9, 0.22, CORAL, 3.5))
    b.append(txt(704, 124, 'WIDE', size=13.5, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(956, 108, 'NARROW', size=13.5, fill=CORAL, font=MONO, weight='700', anchor='end'))
    b.append(txt(832, 344, 'Wide shapes tone. Narrow fixes one problem.', size=12.4, fill=MUT, anchor='middle'))
    return fig(1000, 360, ''.join(b))


def eq_practice():
    b = []
    x0, x1, yt, yb = 76, 958, 72, 302
    fmin, fmax, ymax, ymin = 20, 20000, 15, -6
    def yv(v):
        return yt + (ymax - v) / (ymax - ymin) * (yb - yt)
    b.append(rect(x0, yt, x1 - x0, yb - yt, fill=PAPER2, stroke=LINE, sw=1.2, rx=10))
    xa, xb = logx(4000, fmin, fmax, x0, x1), logx(8000, fmin, fmax, x0, x1)
    b.append(rect(xa, yt, xb - xa, yb - yt, fill=CORAL_PALE, opacity=0.5, rx=2))
    b.append(txt((xa + xb) / 2, 272, 'HARSH', size=12, fill=CORAL, font=MONO, weight='700', anchor='middle'))
    b.append(txt((xa + xb) / 2, 288, 'ZONE', size=12, fill=CORAL, font=MONO, weight='700', anchor='middle'))
    for v in (15, 9, 3, 0, -6):
        b.append(line(x0, yv(v), x1, yv(v), stroke=INK if v == 0 else LINE, sw=1.4 if v == 0 else 1, dash=None if v == 0 else '3 5'))
        b.append(txt(x0 - 10, yv(v) + 5, f'{v:+d}' if v else '0 dB', size=14.5, fill=MUT, font=MONO, anchor='end'))
    b.append(path(curve(lambda f: bell_db(f, 5900, 11.9, 0.55), fmin, fmax, x0, x1, ymax, ymin, yt, yb), stroke=CORAL, sw=4))
    b.append(path(curve(lambda f: bell_db(f, 5400, 12.2, 0.55), fmin, fmax, x0, x1, ymax, ymin, yt, yb), stroke=VIOLET, sw=3, dash='8 6'))
    b.append(path(curve(lambda f: bell_db(f, 58, 10.3, 0.7), fmin, fmax, x0, x1, ymax, ymin, yt, yb, fmin_plot=24), stroke=TEAL, sw=4))
    b.append(freq_axis(x0, x1, yb, fmin, fmax, size=15))
    b.append(txt(x0, 26, 'CONGA  +10.3 dB @ 58 Hz', size=15.5, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(x1, 26, 'SNARE  +12.2 dB @ 5.4 kHz', size=15.5, fill=VIOLET, font=MONO, weight='700', anchor='end'))
    b.append(txt(x1, 48, 'HH1  +11.9 dB @ 5.9 kHz', size=15.5, fill=CORAL, font=MONO, weight='700', anchor='end'))
    b.append(circle(logx(5900, fmin, fmax, x0, x1), yv(11.9), 6, fill=CORAL))
    b.append(circle(logx(5400, fmin, fmax, x0, x1), yv(12.2), 6, fill=VIOLET))
    b.append(circle(logx(58, fmin, fmax, x0, x1), yv(10.3), 6, fill=TEAL))
    b.append(txt(x0, 344, 'Three real EQ boosts from the saved show. Curve shapes are illustrative; frequency and gain are from the show data.', size=14.2, fill=MUT))
    b.append(txt(x0, 368, 'The 192 Hz high-pass filter on the conga removes that 58 Hz boost before it reaches the output.', size=13.5, fill=INK, font=MONO, weight='700'))
    return fig(1000, 380, ''.join(b))


def compressor_fig():
    b = []
    # left transfer curve
    b.append(rect(0, 0, 500, 404, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 30, 'TRANSFER CURVE  ·  input vs output', size=15, fill=INK, font=MONO, weight='700', ls='0.6'))
    x0, x1, yt, yb = 74, 462, 70, 330
    def px(v): return x0 + (v + 48) / 48 * (x1 - x0)
    def py(v): return yb - (v + 48) / 48 * (yb - yt)
    b.append(line(x0, yt, x0, yb, stroke=INK, sw=1.4)); b.append(line(x0, yb, x1, yb, stroke=INK, sw=1.4))
    for v in (-48, -36, -24, -12, 0):
        b.append(line(px(v), yb, px(v), yb + 5, stroke=MUT, sw=1.2)); b.append(txt(px(v), yb + 23, str(v), size=13.5, fill=MUT, font=MONO, anchor='middle'))
        b.append(line(x0 - 5, py(v), x0, py(v), stroke=MUT, sw=1.2)); b.append(txt(x0 - 10, py(v) + 4, str(v), size=13.5, fill=MUT, font=MONO, anchor='end'))
    b.append(txt((x0 + x1) / 2, 382, 'INPUT LEVEL (dB)', size=13.5, fill=MUT, font=MONO, anchor='middle', weight='700'))
    b.append(txt(16, 56, 'OUT (dB)', size=13, fill=MUT, font=MONO, weight='700'))
    b.append(line(px(-48), py(-48), px(0), py(0), stroke=MUT, sw=1.6, dash='5 5'))
    b.append(txt(px(-13), py(-11) - 10, 'no compressor', size=13.2, fill=MUT, font=MONO, anchor='end'))
    # threshold shade
    thr = -20
    b.append(rect(px(thr), yt, px(0) - px(thr), yb - yt, fill=AMBER_PALE, opacity=0.55))
    b.append(line(px(thr), yt, px(thr), yb, stroke=AMBER, sw=1.6, dash='4 4'))
    b.append(txt(px(thr) + 8, yt + 22, 'above threshold', size=13.5, fill='#8A5A08', font=MONO, weight='700'))
    # curves ratio 4 and 2
    def comp(v, r): return v if v < thr else thr + (v - thr) / r
    def path_comp(r, col, sw, dash=None):
        pts = []
        for i in range(121):
            v = -48 + 48 * i / 120
            pts.append(f'{fmt(px(v))} {fmt(py(comp(v, r)))}')
        return path('M ' + ' L '.join(pts), stroke=col, sw=sw, dash=dash)
    b.append(path_comp(2, TEAL, 2.4, '7 6'))
    b.append(path_comp(4, AMBER, 4))
    # point at input -8 -> output -17
    vin, vout = -8, comp(-8, 4)
    b.append(line(px(vin), yb, px(vin), py(vout), stroke=CORAL, sw=1.2, dash='3 4'))
    b.append(line(x0, py(vout), px(vin), py(vout), stroke=CORAL, sw=1.2, dash='3 4'))
    b.append(circle(px(vin), py(vout), 7, fill=CORAL))
    b.append(txt(px(vin) - 8, py(vout) - 14, '−8 in → −17 out', size=14, fill=CORAL, font=MONO, weight='700', anchor='end'))
    b.append(txt(px(-32), py(-27), '4:1', size=15, fill=AMBER, font=MONO, weight='700'))
    b.append(txt(px(-32), py(-40), '2:1', size=15, fill=TEAL, font=MONO, weight='700'))

    # right time chart
    b.append(rect(520, 0, 480, 404, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(542, 30, 'OVER TIME  ·  attack and release', size=15, fill=INK, font=MONO, weight='700', ls='0.6'))
    tx0, tx1, tyt, tyb = 570, 974, 70, 310
    def ty(v): return tyt + (0 - v) / 48 * (tyb - tyt)
    b.append(line(tx0, tyt, tx0, tyb, stroke=INK, sw=1.4)); b.append(line(tx0, tyb, tx1, tyb, stroke=INK, sw=1.4))
    for v in (0, -12, -24, -36, -48):
        b.append(line(tx0, ty(v), tx1, ty(v), stroke=LINE, sw=1, dash='3 5'))
        b.append(txt(tx0 - 8, ty(v) + 4, str(v), size=13.5, fill=MUT, font=MONO, anchor='end'))
    b.append(line(tx0, ty(-20), tx1, ty(-20), stroke=AMBER, sw=1.4, dash='4 4'))
    b.append(txt(tx1, ty(-20) - 8, 'threshold −20 dB', size=13.5, fill='#8A5A08', font=MONO, anchor='end', weight='700'))
    n = 160
    def level_in(t):
        # dB envelope: quiet around -27 with small wiggles, loud bump +14 dB around middle
        base = -27 + 2.2 * math.sin(2 * math.pi * 3.1 * t) + 1.4 * math.sin(2 * math.pi * 7 * t + 0.5)
        bump = 14 * math.exp(-((t - 0.52) / 0.105) ** 2)
        return min(-3, base + bump)
    def level_out(t):
        raw = level_in(t)
        over = max(0, raw - (-20))
        # smooth gain reduction with attack/release
        return raw - over * 0.75
    pin, pout = [], []
    for i in range(n + 1):
        t = i / n
        x = tx0 + t * (tx1 - tx0)
        pin.append(f'{fmt(x)} {fmt(ty(level_in(t)))}')
        pout.append(f'{fmt(x)} {fmt(ty(level_out(t)))}')
    # gain reduction fill between
    area = 'M ' + ' L '.join(pin) + ' L ' + ' L '.join(reversed(pout)) + ' Z'
    b.append(path(area, fill=AMBER, stroke='none', opacity=0.18))
    b.append(path('M ' + ' L '.join(pin), stroke=MUT, sw=2, dash='6 5'))
    b.append(path('M ' + ' L '.join(pout), stroke=AMBER, sw=4))
    b.append(txt(tx0 + 6, ty(-43), 'dashed = input', size=13.5, fill=MUT, font=MONO))
    b.append(txt(tx1, ty(-43), 'solid = output', size=13.5, fill=AMBER, font=MONO, anchor='end', weight='700'))
    b.append(txt(tx0 + (tx1 - tx0) * 0.52, ty(-9), 'GAIN REDUCTION', size=13.5, fill='#8A5A08', font=MONO, weight='700', anchor='middle'))
    b.append(txt(542, 360, 'Threshold = where it starts. Ratio = how hard it holds.', size=13.0, fill=INK, font=MONO, weight='700'))
    b.append(txt(542, 382, 'Attack = how fast it clamps. Release = how fast it lets go.', size=13.0, fill=MUT))
    return fig(1000, 404, ''.join(b))


def gate_fig():
    b = []
    x0, x1, yt, yb = 76, 958, 52, 280
    def tx(t): return x0 + t / 3 * (x1 - x0)
    def ty(v): return yt + (0 - v) / 60 * (yb - yt)
    b.append(rect(x0, yt, x1 - x0, yb - yt, fill=PAPER2, stroke=LINE, sw=1.2, rx=10))
    for v in (0, -12, -24, -36, -48, -60):
        b.append(line(x0, ty(v), x1, ty(v), stroke=LINE if v else INK, sw=1, dash='3 5'))
        b.append(txt(x0 - 10, ty(v) + 4, str(v), size=13.5, fill=MUT, font=MONO, anchor='end'))
    b.append(line(x0, ty(-30), x1, ty(-30), stroke=CORAL, sw=1.6, dash='5 5'))
    b.append(txt(x1 - 4, ty(-30) - 9, 'THRESHOLD  −30 dB', size=14, fill=CORAL, font=MONO, weight='700', anchor='end'))
    def env(t):
        if t < 0.2: return -60
        if t < 0.35: return -60 + (t - 0.2) / 0.15 * 36
        if t < 0.75: return -24 + 3 * math.sin(2 * math.pi * 4 * (t - 0.35))
        if t < 0.9: return -24 - (t - 0.75) / 0.15 * 20
        if t < 1.35: return -60
        if t < 1.5: return -60 + (t - 1.35) / 0.15 * 42
        if t < 1.02 + 0.58: return -18 + 2 * math.sin(2 * math.pi * 4 * (t - 1.5))
        return -18 - (t - 2.08) / 0.92 * 36
    def gated(t):
        e = env(t)
        if 1.0 < t < 1.04:
            return None
        if e < -34 and 2.15 < t < 2.95:
            return -60
        return e
    pts = []
    for i in range(301):
        t = 3 * i / 300
        if 0.95 < t < 1.0:
            pts.append(None)
        else:
            pts.append(f'{fmt(tx(t))} {fmt(ty(env(t)))}')
    b.append(path('M ' + ' L '.join(p for p in pts if p), stroke=MUT, sw=2, dash='6 5'))
    segs, cur = [], []
    for i in range(301):
        t = 3 * i / 300
        g = gated(t)
        if 0.93 < t < 1.0 or g is None:
            if cur:
                segs.append(cur); cur = []
            continue
        cur.append((t, g))
    if cur: segs.append(cur)
    for seg in segs:
        b.append(path('M ' + ' L '.join(f'{fmt(tx(t))} {fmt(ty(v))}' for t, v in seg), stroke=TEAL, sw=4))
    for a, c, lab in ((0.35, 0.9, 'OPEN'), (1.5, 2.42, 'OPEN')):
        b.append(rect(tx(a), yt, tx(c) - tx(a), yb - yt, fill=TEAL, opacity=0.07))
        b.append(txt((tx(a) + tx(c)) / 2, yt + 20, lab, size=13.5, fill=TEAL, font=MONO, weight='700', anchor='middle'))
    b.append(rect(tx(2.42), yt, tx(2.95) - tx(2.42), yb - yt, fill=CORAL, opacity=0.10))
    b.append(txt(tx(2.68), yt + 20, 'GATE SHUT', size=13.5, fill=CORAL, font=MONO, weight='700', anchor='middle'))
    b.append(txt(tx(0.35), ty(-13), 'attack', size=13.5, fill=MUT, font=MONO, anchor='middle'))
    b.append(txt(tx(1.5), ty(-9), 'attack', size=13.5, fill=MUT, font=MONO, anchor='middle'))
    b.append(txt(tx(2.16), ty(-7), 'hold', size=13.5, fill='#8A5A08', font=MONO, anchor='middle', weight='700'))
    b.append(txt(tx(2.62), ty(-45), 'release', size=13.5, fill=CORAL, font=MONO, anchor='middle', weight='700'))
    b.append(line(tx(2.08), ty(-40), tx(2.42), ty(-31), stroke=CORAL, sw=1.4, dash='3 3'))
    b.append(txt(tx(2.15), ty(-52), 'the natural tail is cut off here', size=14, fill=CORAL, font=MONO, weight='700', anchor='middle'))
    b.append(txt(x0, 314, 'Dashed grey = input. Solid teal = output after the gate. It opens above the threshold and closes below it.', size=13.5, fill=MUT))
    b.append(txt(x0, 338, 'Threshold = when it opens. Range = how deep. Attack, hold, release = how fast it moves.', size=13.5, fill=INK, font=MONO, weight='700'))
    return fig(1000, 354, ''.join(b))


def fader_dca():
    b = []
    b.append(rect(0, 0, 300, 438, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 30, 'FADER  ·  level in dB', size=15, fill=INK, font=MONO, weight='700', ls='0.6'))
    fx, ty0, ty1 = 74, 68, 372
    marks = [10, 6, 0, -6, -12, -20, -30, -50]
    def fy(v): return ty1 - (v + 50) / 60 * (ty1 - ty0)
    b.append(line(fx, ty0, fx, ty1, stroke='#B9C3BA', sw=8, cap='round'))
    b.append(line(fx, fy(0), fx, ty1, stroke=TEAL, sw=8, cap='round'))
    for v in marks:
        y = fy(v)
        b.append(line(fx + 12, y, fx + 24, y, stroke=INK if v == 0 else MUT, sw=1.6 if v == 0 else 1.2))
        lab = '−∞' if v == -50 else (f'{v:+d}' if v > 0 else str(v))
        b.append(txt(fx + 32, y + 5, lab, size=14.5, fill=INK if v == 0 else MUT, font=MONO, weight='700' if v == 0 else '400'))
        if v == 0:
            b.append(txt(fx + 74, y + 5, 'UNITY', size=13.5, fill=TEAL, font=MONO, weight='700'))
    b.append(rect(fx - 30, fy(0) - 13, 60, 26, fill=INK, rx=8))
    b.append(line(fx - 20, fy(0), fx + 20, fy(0), stroke=WHITE, sw=2.5))
    b.append(txt(22, 402, '+6 dB doubles the voltage.', size=14, fill=MUT))
    b.append(txt(22, 423, '−6 dB halves it.  −∞ dB is off.', size=14, fill=MUT))

    x = 330; w = 670
    def card(y, h, title, desc, col):
        b.append(rect(x, y, w, h, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
        b.append(txt(x + 20, y + 30, title, size=18, fill=INK, font=DISP))
        b.append(txt(x + w - 20, y + 30, desc, size=13.6, fill=col, font=MONO, weight='700', anchor='end'))
    card(0, 80, 'FADER', 'one channel · one level', TEAL)
    for i in range(4):
        cx = x + 36 + i * 34
        b.append(line(cx, 46, cx, 66, stroke=TEAL, sw=3))
        b.append(circle(cx, 56, 6, fill=TEAL))
    b.append(txt(x + 190, 61, 'Each input has its own fader. Moving it changes only that channel.', size=14, fill=MUT))
    card(94, 104, 'DCA', 'remote control · no audio bus', AMBER)
    b.append(circle(x + 48, 146, 15, fill=AMBER))
    b.append(txt(x + 48, 152, 'DCA', size=12, fill=INK, font=MONO, weight='700', anchor='middle'))
    for i in range(4):
        cx = x + 160 + i * 52
        b.append(line(cx, 116, cx, 172, stroke='#B9C3BA', sw=6, cap='round'))
        b.append(rect(cx - 12, 140 - i * 5, 24, 10, fill=INK, rx=4))
        b.append(line(x + 64, 146, cx - 16, 146, stroke=AMBER, sw=1.6, dash='4 4'))
    b.append(txt(x + 400, 152, 'no audio path', size=13.5, fill=MUT, font=MONO))
    b.append(txt(x + 190, 190, 'One fader moves its members. Audio keeps its own path.', size=14, fill=MUT))
    card(212, 112, 'GROUP', 'audio sub-mix · has its own bus', VIOLET)
    ys = [244, 270, 296]
    for i, yy in enumerate(ys):
        cx = x + 40 + i * 26
        b.append(rect(cx, yy - 7, 16, 14, fill=VIOLET, rx=4))
        b.append(path(f'M {cx + 16} {yy} C {x + 160} {yy} {x + 180} 274 {x + 230} 274', stroke=VIOLET, sw=2))
    b.append(rect(x + 234, 256, 76, 36, fill=VIOLET, rx=10))
    b.append(txt(x + 272, 280, 'GROUP', size=12.5, fill=WHITE, font=MONO, weight='700', anchor='middle'))
    b.append(arrow(x + 312, 274, x + 360, 274, stroke=TEAL, sw=2.4, head=8))
    b.append(txt(x + 372, 280, 'LR', size=15, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(x + 190, 316, 'Summed into a new mix with its own EQ, comp and fader.', size=14, fill=MUT))
    card(338, 100, 'MUTE GROUP', 'one button · mutes members', CORAL)
    for i in range(4):
        cx = x + 44 + i * 34
        b.append(rect(cx - 11, 366, 22, 22, fill=CORAL if i < 3 else '#DCE2DA', rx=6))
        if i < 3:
            b.append(line(cx - 5, 377, cx + 5, 377, stroke=WHITE, sw=2))
    b.append(txt(x + 190, 388, 'A switch that mutes members. No audio passes through.', size=14, fill=MUT))
    b.append(txt(x + 190, 414, 'DCAs balance. Groups process. Mute groups silence.', size=13.2, fill=INK, font=MONO, weight='700'))
    return fig(1000, 438, ''.join(b))


FIGS_A = {
    'cover_art': cover_art,
    'desk_overview': desk_overview,
    'sound_basics': sound_basics,
    'db_ladder': db_ladder,
    'freq_map': freq_map,
    'stereo_phase': stereo_phase,
    'channel_strip': channel_strip,
    'gain_stage': gain_stage,
    'hpf': hpf_fig,
    'eq_anatomy': eq_anatomy,
    'eq_practice': eq_practice,
    'compressor': compressor_fig,
    'gate': gate_fig,
    'fader_dca': fader_dca,
}
