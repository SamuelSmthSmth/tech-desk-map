"""Dark chapter-opener illustrations."""
from figlib import *
import math


def opener_1():
    b = []
    for x in range(0, 1001, 50):
        b.append(line(x, 0, x, 310, stroke=DARK_GRID, sw=1))
    b.append(path(wave(0, 1000, 82, 42, 3.2), stroke=TEAL_L, sw=4))
    b.append(path(wave(0, 1000, 162, 30, 8.0), stroke=AMBER_L, sw=3))
    b.append(path(composite_wave(0, 1000, 246, 54, 5.0), stroke=CORAL_L, sw=3.5))
    b.append(txt(16, 34, 'AMPLITUDE', size=14, fill=TEAL_L, font=MONO, weight='700', ls='1.5'))
    b.append(txt(16, 128, 'FREQUENCY', size=14, fill=AMBER_L, font=MONO, weight='700', ls='1.5'))
    b.append(txt(16, 194, 'TONE / HARMONICS', size=14, fill=CORAL_L, font=MONO, weight='700', ls='1.5'))
    b.append(txt(984, 34, 'AIR MOVING → VOLTAGE → NUMBERS', size=13, fill=DARK_MUT, font=MONO, anchor='end', ls='1'))
    return fig(1000, 310, ''.join(b))


def opener_2():
    b = []
    for x in range(0, 1001, 50):
        b.append(line(x, 0, x, 310, stroke=DARK_GRID, sw=1))
    stages = ['GAIN', 'HPF', 'GATE', 'PEQ', 'COMP', 'FADER', 'SENDS']
    x0, w, gap, y = 10, 124, 16, 112
    b.append(path(wave(0, 40, 172, 42, 1.0, phase=0.2), stroke=TEAL_L, sw=4))
    for i, s in enumerate(stages):
        x = x0 + 40 + i * (w + gap) - 20
        col = [TEAL_L, TEAL_L, AMBER_L, VIOLET, CORAL_L, TEAL_L, AMBER_L][i]
        fill = '#122a2e' if i % 2 == 0 else '#15282c'
        b.append(rect(x, y, w, 112, fill=fill, stroke=col, sw=1.6, rx=14))
        b.append(txt(x + 14, y + 28, f'0{i + 1}', size=13, fill=col, font=MONO, weight='700'))
        b.append(txt(x + 14, y + 74, s, size=23, fill=WHITE, font=DISP))
        b.append(circle(x + w / 2, y + 112, 5, fill=col))
        if i < len(stages) - 1:
            b.append(arrow(x + w + 2, y + 56, x + w + gap - 2, y + 56, stroke=DARK_MUT, sw=1.8, head=7))
    b.append(txt(190, 70, 'ONE INPUT  ·  ONE JOURNEY', size=15, fill=DARK_MUT, font=MONO, weight='700', ls='1.4'))
    b.append(txt(10, 278, 'SET THE LEVEL  →  CLEAN THE LOW END  →  SHAPE THE TONE  →  CONTROL THE DYNAMICS  →  SEND IT WHERE IT GOES', size=13, fill=DARK_MUT, font=MONO, ls='0.3'))
    return fig(1000, 310, ''.join(b))


def opener_3():
    b = []
    for x in range(0, 1001, 50):
        b.append(line(x, 0, x, 310, stroke=DARK_GRID, sw=1))
    b.append(path(wave(0, 270, 156, 46, 1.8), stroke=WHITE, sw=4))
    b.append(arrow(270, 156, 340, 156, stroke=WHITE, sw=4, head=11))
    b.append(circle(348, 156, 12, fill=AMBER_L))
    # branches
    branches = [(56, 'MAIN LR', 'house speakers', TEAL_L), (122, 'MIX / AUX', 'monitors · Studio', '#B6A9F5'), (188, 'FX', 'reverb · delay', CORAL_L), (254, 'MATRIX', 'STREAM → ATEM', AMBER_L)]
    for y, name, sub, col in branches:
        b.append(path(f'M 360 156 C 470 156 470 {y} 600 {y}', stroke=col, sw=4))
        b.append(circle(604, y, 10, fill=col))
        b.append(txt(630, y - 4, name, size=24, fill=col, font=DISP))
        b.append(txt(630, y + 18, sub, size=13.5, fill=DARK_MUT, font=MONO))
        # little outgoing wave
        b.append(path(wave(870, 1000, y, 16, 2.2), stroke=col, sw=2, opacity=0.65))
    b.append(txt(10, 282, 'ONE SOURCE  →  SEVERAL ROADS  →  DIFFERENT LISTENERS', size=14, fill=DARK_MUT, font=MONO, ls='1.2'))
    return fig(1000, 310, ''.join(b))


def opener_4():
    b = []
    for x in range(0, 1001, 50):
        b.append(line(x, 0, x, 310, stroke=DARK_GRID, sw=1))
    b.append(path(wave(0, 430, 156, 54, 2.2), stroke=WHITE, sw=4))
    b.append(circle(430, 156, 8, fill=AMBER_L))
    b.append(path('M 430 156 C 520 156 530 84 640 84', stroke=AMBER_L, sw=5))
    b.append(path('M 430 156 C 520 156 530 228 640 228', stroke=TEAL_L, sw=5))
    # room side
    b.append(rect(672, 40, 84, 88, fill='none', stroke=AMBER_L, sw=4, rx=10))
    b.append(circle(714, 70, 12, fill='none', stroke=AMBER_L, sw=3.5))
    b.append(circle(714, 102, 20, fill='none', stroke=AMBER_L, sw=3.5))
    for r in (22, 40, 58):
        b.append(f'<path d="M 628 {84 - r} A {r} {r} 0 0 1 628 {84 + r}" fill="none" stroke="{AMBER_L}" stroke-width="3" opacity="{max(0.2, 0.75 - r / 100)}"/>')
    b.append(txt(784, 78, 'THE ROOM', size=28, fill=AMBER_L, font=DISP))
    b.append(txt(784, 102, 'speakers + air + people', size=13.5, fill=DARK_MUT, font=MONO))
    # stream side
    b.append(path(wave(648, 720, 228, 30, 2.2), stroke=TEAL_L, sw=4))
    b.append(path('M 720 228 L 800 228', stroke=TEAL_L, sw=4, dash='2 10'))
    b.append(rect(800, 198, 62, 52, fill='none', stroke=TEAL_L, sw=4, rx=8))
    b.append(f'<polygon points="824,212 824,236 843,224" fill="{TEAL_L}"/>')
    b.append(txt(784, 280, 'THE STREAM', size=28, fill=TEAL_L, font=DISP))
    b.append(txt(784, 302, 'mix + cable + platform', size=13.5, fill=DARK_MUT, font=MONO))
    b.append(txt(10, 290, 'SAME SOURCES  ·  TWO DIFFERENT LISTENERS', size=14, fill=DARK_MUT, font=MONO, ls='1.2'))
    return fig(1000, 310, ''.join(b))


def opener_5():
    b = []
    for x in range(0, 1001, 50):
        b.append(line(x, 0, x, 310, stroke=DARK_GRID, sw=1))
    for i in range(12):
        x = 42 + i * 78
        b.append(line(x, 32, x, 288, stroke='#243B3E', sw=3))
        knob_y = [72, 146, 104, 218, 86, 170, 250, 126, 196, 92, 228, 150][i]
        col = [TEAL_L, AMBER_L, TEAL_L, CORAL_L, TEAL_L, '#B6A9F5', AMBER_L, TEAL_L, AMBER_L, CORAL_L, TEAL_L, AMBER_L][i]
        b.append(rect(x - 25, knob_y - 10, 50, 20, fill=col, rx=6))
        b.append(line(x - 14, knob_y, x + 14, knob_y, stroke=DARK_BG, sw=2.5, opacity=0.5))
        b.append(txt(x, 22, f'{i + 1:02d}', size=11.5, fill=DARK_MUT, font=MONO, anchor='middle'))
    b.append(txt(10, 304, 'SCENES  ·  LAYERS  ·  DCA  ·  SOFTKEYS  ·  THE SHOW FILE', size=13, fill=DARK_MUT, font=MONO, ls='1.2'))
    return fig(1000, 310, ''.join(b))


OPENER_ART = {
    'opener_1': opener_1,
    'opener_2': opener_2,
    'opener_3': opener_3,
    'opener_4': opener_4,
    'opener_5': opener_5,
}
