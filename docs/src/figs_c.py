"""Concept-first figures for the second edition of the guide."""
import math
from figlib import *


def flowpath(d, stroke=TEAL, sw=2.4, opacity=None):
    a = (f' fill="none" stroke="{stroke}" stroke-width="{fmt(sw)}" '
         'stroke-linecap="round" stroke-linejoin="round" class="flow"')
    if opacity is not None:
        a += f' opacity="{opacity}"'
    return f'<path d="{d}"{a}/>'


def card(x, y, w, h, title, sub=None, col=TEAL, pale=PAPER2):
    out = rect(x, y, w, h, fill=pale, stroke=LINE, sw=1.2, rx=14)
    out += rect(x, y, 6, h, fill=col, rx=3)
    out += txt(x + 20, y + 30, title, size=15, fill=INK, font=MONO, weight='700', ls='0.5')
    if sub:
        out += txt(x + 20, y + 52, sub, size=13.5, fill=MUT)
    return out


def signal_path():
    b = []
    boxes = [
        (0, 150, 'SOURCES', TEAL, ['voice · mic', 'instrument · DI', 'playback · line']),
        (186, 236, 'INPUT CHANNEL', TEAL, ['preamp → filter', 'dynamics → tone', 'fader → sends']),
        (458, 196, 'BUSES', VIOLET, ['MAIN LR', 'mixes / aux / groups', 'matrices · FX']),
        (690, 150, 'OUTPUTS', AMBER, ['patch matrix', 'analogue sockets', 'digital ports']),
        (876, 124, 'LISTENERS', CORAL, ['room', 'stream', 'recorder']),
    ]
    for x, w, title, col, rows in boxes:
        b.append(rect(x, 40, w, 134, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
        b.append(rect(x, 40, w, 6, fill=col, rx=3))
        b.append(txt(x + 14, 72, title, size=14.5, fill=col if col != AMBER else '#8A5A08', font=MONO, weight='700', ls='0.4'))
        b.append(lines(x + 14, 100, rows, size=14, lh=21, fill=INK))
    for x1, x2 in ((152, 182), (424, 454), (656, 686), (842, 872)):
        b.append(flowpath(f'M {x1} 108 L {x2} 108', TEAL, 2.6))

    # zoom band: one channel
    b.append(txt(0, 212, 'INSIDE ONE CHANNEL  ·  SIGNAL FLOWS LEFT TO RIGHT', size=14, fill=MUT, font=MONO, weight='700', ls=0.8))
    stages = [('PREAMP', 'lift the mic signal'), ('FILTER', 'cut rumble first'), ('GATE', 'mute below a level'),
              ('EQ', 'shape the tone'), ('COMP', 'control loud moments'), ('FADER', 'set the level')]
    w, gap = 153, 10.4
    for i, (name, desc) in enumerate(stages):
        x = i * (w + gap)
        col = [TEAL, TEAL, AMBER, VIOLET, CORAL, TEAL][i]
        b.append(rect(x, 228, w, 96, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
        b.append(txt(x + 14, 254, f'0{i + 1}', size=12, fill=col if col != AMBER else '#8A5A08', font=MONO, weight='700'))
        b.append(txt(x + 14, 285, name, size=19, fill=INK, font=DISP))
        b.append(txt(x + 14, 309, desc, size=13, fill=MUT))
        if i < 5:
            b.append(flowpath(f'M {x + w + 1} 276 L {x + w + gap - 1} 276', MUT, 1.8))

    # three listeners
    cards = [
        (0, 'THE ROOM', AMBER, ['Hears speakers + air + people.', 'Adds space and bass. Hides small faults.']),
        (340, 'THE STREAM', CORAL, ['Hears only the mix you send.', 'No room. Every jump is clear to hear.']),
        (680, 'THE RECORDING', TEAL, ['Stores a clean copy for later.', 'Direct outs or a chosen bus.']),
    ]
    for x, title, col, rows in cards:
        b.append(rect(x, 356, 320, 98, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
        b.append(circle(x + 26, 386, 7, fill=col))
        b.append(txt(x + 42, 392, title, size=14.5, fill=INK, font=MONO, weight='700', ls=0.5))
        b.append(lines(x + 22, 420, rows, size=14, lh=20, fill=MUT))
    return fig(1000, 458, ''.join(b))


def phase_width():
    b = []
    b.append(rect(0, 0, 484, 196, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 30, 'IN PHASE  ·  the waves add', size=15, fill=INK, font=MONO, weight='700'))
    b.append(path(wave(24, 460, 92, 36, 2.4), stroke=TEAL, sw=3.5))
    b.append(path(wave(24, 460, 92, 36, 2.4), stroke=AMBER_L, sw=2, dash='9 6'))
    b.append(txt(24, 146, 'LEFT  —  solid', size=13, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(460, 146, 'RIGHT  —  dashed', size=13, fill='#8A5A08', font=MONO, weight='700', anchor='end'))
    b.append(txt(24, 178, 'They push together. The sound is strong and full.', size=14, fill=MUT))

    b.append(rect(0, 212, 484, 196, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 242, 'OUT OF PHASE  ·  the waves cancel', size=15, fill=INK, font=MONO, weight='700'))
    b.append(path(wave(24, 460, 304, 34, 2.4), stroke=TEAL, sw=3.5))
    b.append(path(wave(24, 460, 304, 34, 2.4, phase=0.5), stroke=AMBER_L, sw=2.2, dash='9 6'))
    b.append(txt(24, 358, 'They push opposite ways. Low end can disappear.', size=14, fill=CORAL, font=MONO, weight='700'))
    b.append(txt(24, 382, 'Two mics on one source can do this. Flip one polarity (Ø) to test.', size=13.5, fill=MUT))

    b.append(rect(508, 0, 492, 196, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(530, 30, 'CORRELATION  ·  how similar are L and R?', size=15, fill=INK, font=MONO, weight='700'))
    mx0, mx1, my = 550, 950, 96
    def cx(v):
        return mx0 + (v + 1) / 2 * (mx1 - mx0)
    for a, c, fill in ((-1, -0.4, '#E8B9AC'), (-0.4, 0.4, '#DDE4DC'), (0.4, 0.9, '#CFE2DB'), (0.9, 1, '#B6D6CD')):
        b.append(rect(cx(a), my - 16, cx(c) - cx(a), 32, fill=fill))
    for v, lab in ((-1, '−1 opposite'), (0, '0 unrelated'), (1, '+1 identical')):
        x = cx(v)
        b.append(line(x, my - 22, x, my + 22, stroke=INK, sw=1.4))
        b.append(txt(x, my + 46, lab, size=13, fill=MUT, font=MONO, anchor='middle' if v == 0 else ('start' if v < 0 else 'end')))
    b.append(circle(cx(0.95), my, 6, fill=TEAL))
    b.append(txt(cx(0.95) - 12, my - 28, 'near +1 = close to mono', size=13, fill=TEAL, font=MONO, weight='700', anchor='end'))
    b.append(txt(530, 178, 'Width needs difference. One signal in two speakers is dual mono.', size=13.5, fill=MUT))

    b.append(rect(508, 212, 492, 196, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(530, 242, 'POLARITY (Ø)  ·  a safe test', size=15, fill=INK, font=MONO, weight='700'))
    b.append(path(wave(534, 692, 300, 28, 1.3), stroke=TEAL, sw=3.5))
    b.append(path(wave(710, 868, 300, 28, 1.3, phase=0.5), stroke=CORAL, sw=3.5))
    b.append(txt(534, 354, 'normal', size=13, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(710, 354, 'flipped (Ø)', size=13, fill=CORAL, font=MONO, weight='700'))
    b.append(txt(888, 300, '↔', size=26, fill=MUT, font=MONO, anchor='middle'))
    b.append(txt(530, 382, 'Flip one mic. If the sound fills in, the pair was out of phase.', size=13.5, fill=MUT))
    return fig(1000, 410, ''.join(b))


def digital_audio():
    b = []
    b.append(rect(0, 0, 320, 350, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(20, 30, '1 · SAMPLE', size=15, fill=INK, font=MONO, weight='700'))
    b.append(txt(20, 52, 'How often we measure the wave.', size=13.5, fill=MUT))
    p = []
    for i in range(121):
        t = i / 120
        x = 28 + t * 264
        y = 138 - 44 * math.sin(2 * math.pi * 2.2 * t)
        p.append(f'{fmt(x)} {fmt(y)}')
    b.append(path('M ' + ' L '.join(p), stroke=LINE, sw=2.5))
    b.append(line(28, 160, 292, 160, stroke=LINE, sw=1))
    for k in range(1, 15):
        t = k / 15
        x = 28 + t * 264
        y = 138 - 44 * math.sin(2 * math.pi * 2.2 * t)
        b.append(line(x, 160, x, y + 3, stroke=TEAL, sw=1.4))
        b.append(circle(x, y, 4.2, fill=TEAL))
    b.append(txt(20, 202, '48 kHz = 48,000 samples per second.', size=14, fill=INK, font=MONO, weight='700'))
    b.append(txt(20, 226, 'Rule: sample more than twice per cycle.', size=13.5, fill=MUT))
    b.append(txt(20, 248, '20 kHz (top of hearing) needs > 40 kHz.', size=13.5, fill=MUT))
    b.append(txt(20, 286, '44.1 · 48 · 96 kHz', size=15, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(20, 310, 'The SQ5 runs at 96 kHz.', size=13.5, fill=MUT))
    b.append(txt(20, 334, 'One sample lasts about 0.01 ms.', size=13.5, fill=MUT))

    b.append(rect(340, 0, 320, 350, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(360, 30, '2 · QUANTISE', size=15, fill=INK, font=MONO, weight='700'))
    b.append(txt(360, 52, 'How precisely we store each sample.', size=13.5, fill=MUT))
    pp, jj = [], []
    for i in range(97):
        t = i / 96
        x = 368 + t * 264
        v = math.sin(2 * math.pi * 2.2 * t)
        pp.append(f'{fmt(x)} {fmt(138 - 44 * v)}')
        q = round(v * 6) / 6
        jj.append(f'{fmt(x)} {fmt(138 - 44 * q)}')
    b.append(path('M ' + ' L '.join(pp), stroke=LINE, sw=2.5))
    b.append(path('M ' + ' L '.join(jj), stroke=AMBER, sw=3))
    b.append(txt(360, 206, 'Smooth blue line = real wave.', size=13.5, fill=MUT))
    b.append(txt(360, 228, 'Amber steps = stored numbers.', size=13.5, fill='#8A5A08', font=MONO, weight='700'))
    b.append(txt(360, 266, '16-bit = 65,536 steps', size=14, fill=INK, font=MONO, weight='700'))
    b.append(txt(360, 290, '24-bit = 16.7 million steps', size=14, fill=INK, font=MONO, weight='700'))
    b.append(txt(360, 318, 'More bits = lower noise floor,', size=13.5, fill=MUT))
    b.append(txt(360, 338, 'more dynamic range.', size=13.5, fill=MUT))

    b.append(rect(680, 0, 320, 350, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(700, 30, '3 · CONVERT & CLOCK', size=15, fill=INK, font=MONO, weight='700'))
    b.append(txt(700, 52, 'Each step takes a little time.', size=13.5, fill=MUT))
    for i, (name, col) in enumerate((('A / D', TEAL), ('DSP', VIOLET), ('D / A', AMBER))):
        x = 700 + i * 94
        b.append(rect(x, 78, 78, 50, fill=WHITE, stroke=col, sw=1.8, rx=9))
        b.append(txt(x + 39, 109, name, size=13.5, fill=INK, font=MONO, weight='700', anchor='middle'))
        if i < 2:
            b.append(arrow(x + 79, 103, x + 92, 103, stroke=MUT, sw=1.6, head=6))
    b.append(txt(700, 156, 'analogue → numbers → processing', size=12.5, fill=MUT))
    b.append(txt(700, 186, 'Latency = total delay through the chain.', size=13.5, fill=INK))
    b.append(txt(700, 208, 'Keep chains short for live monitoring.', size=13.5, fill=MUT))
    b.append(circle(718, 252, 12, fill=TEAL_PALE, stroke=TEAL, sw=1.5))
    b.append(line(718, 252, 718, 244, stroke=TEAL, sw=1.6)); b.append(line(718, 252, 724, 255, stroke=TEAL, sw=1.6))
    b.append(txt(740, 256, 'One device is the clock master.', size=13.5, fill=INK, font=MONO, weight='700'))
    b.append(txt(740, 278, 'All digital inputs lock to it.', size=13.5, fill=MUT))
    b.append(txt(700, 312, 'A clock fault sounds like clicks', size=13.5, fill=MUT))
    b.append(txt(700, 332, 'or dropouts, not like noise.', size=13.5, fill=MUT))
    return fig(1000, 350, ''.join(b))


def hpf_concept():
    b = []
    x0, x1, yt, yb = 82, 958, 50, 272
    fmin, fmax, ymax, ymin = 20, 20000, 6, -36
    def yv(v):
        return yt + (ymax - v) / (ymax - ymin) * (yb - yt)
    b.append(rect(x0, yt, x1 - x0, yb - yt, fill=PAPER2, stroke=LINE, sw=1.2, rx=10))
    b.append(rect(x0, yt, logx(110, fmin, fmax, x0, x1) - x0, yb - yt, fill=CORAL_PALE, opacity=0.42, rx=8))
    for v in (0, -12, -24, -36):
        b.append(line(x0, yv(v), x1, yv(v), stroke=INK if v == 0 else LINE, sw=1.3 if v == 0 else 1, dash=None if v == 0 else '3 5'))
        b.append(txt(x0 - 10, yv(v) + 5, f'{v:+d}' if v else '0 dB', size=14, fill=MUT, font=MONO, anchor='end'))
    b.append(path(curve(lambda f: hpf_db(f, 80, 2), fmin, fmax, x0, x1, ymax, ymin, yt, yb), stroke=TEAL, sw=3.5))
    b.append(path(curve(lambda f: hpf_db(f, 80, 4), fmin, fmax, x0, x1, ymax, ymin, yt, yb), stroke=TEAL, sw=3, dash='9 6'))
    b.append(path(curve(lambda f: hpf_db(f, 160, 2), fmin, fmax, x0, x1, ymax, ymin, yt, yb), stroke=AMBER, sw=3.5))
    b.append(freq_axis(x0, x1, yb, fmin, fmax, size=14))
    b.append(txt(logx(320, fmin, fmax, x0, x1), yv(-6), '80 Hz · 12 dB/oct', size=14.5, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(logx(700, fmin, fmax, x0, x1), yv(-27), '80 Hz · 24 dB/oct', size=14.5, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(logx(1100, fmin, fmax, x0, x1), yv(-4), '160 Hz · 12 dB/oct', size=14.5, fill='#8A5A08', font=MONO, weight='700'))
    x80 = logx(80, fmin, fmax, x0, x1)
    b.append(circle(x80, yv(-3), 5.5, fill=INK))
    b.append(txt(x80 + 10, yv(-12), 'cutoff (−3 dB)', size=13.5, fill=INK, font=MONO))
    b.append(txt(x0 + 14, yt + 26, 'CUT  ·  rumble, thumps, handling noise', size=13.5, fill=CORAL, font=MONO, weight='700'))
    b.append(txt(x1 - 14, yt + 26, 'KEEP  ·  the notes and body you want', size=13.5, fill='#075756', font=MONO, weight='700', anchor='end'))
    b.append(txt(x0, 314, 'Set the cutoff just below the lowest note or body you want to keep.', size=15, fill=INK, font=MONO, weight='700'))
    b.append(txt(x0, 340, 'Slope tells you how fast the cut deepens: 12 dB per octave is gentle; 24 dB per octave is steep.', size=14, fill=MUT))
    return fig(1000, 356, ''.join(b))


def bus_family():
    b = []
    b.append(txt(0, 24, 'INPUTS', size=13.5, fill=MUT, font=MONO, weight='700', ls=1))
    b.append(txt(236, 24, 'BUSES  ·  THE SHARED ROADS INSIDE THE DESK', size=13.5, fill=MUT, font=MONO, weight='700', ls=0.8))
    b.append(txt(746, 24, 'OUTPUT PATCH', size=13.5, fill=MUT, font=MONO, weight='700', ls=1))
    def in_box(y, h, label='CHANNELS 1–48', sub='input strips'):
        return (rect(0, y, 172, h, fill=PAPER2, stroke=LINE, sw=1.2, rx=12) +
                txt(16, y + 28, label, size=14.5, fill=INK, font=MONO, weight='700') +
                txt(16, y + 48, sub, size=13, fill=MUT))
    # lane 1: main LR
    b.append(in_box(54, 68)); b.append(arrow(174, 88, 232, 88, stroke=TEAL, sw=2.2, head=8))
    b.append(rect(236, 54, 464, 68, fill=TEAL_PALE, stroke=TEAL, sw=1.4, rx=12))
    b.append(txt(256, 84, 'MAIN LR', size=21, fill=INK, font=DISP))
    b.append(txt(256, 106, 'stereo house mix · the main audience mix', size=13.5, fill=INK))
    b.append(arrow(702, 88, 742, 88, stroke=TEAL, sw=2.2, head=8))
    b.append(rect(746, 54, 254, 68, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
    b.append(txt(762, 82, 'Sockets and ports', size=14.5, fill=INK, font=MONO, weight='700'))
    b.append(txt(762, 102, 'house speakers, amps, zones', size=13, fill=MUT))
    # lane 2: mixes
    b.append(in_box(142, 100)); b.append(arrow(174, 192, 232, 192, stroke=VIOLET, sw=2.2, head=8))
    b.append(rect(236, 142, 464, 100, fill=VIOLET_PALE, stroke=VIOLET, sw=1.4, rx=12))
    b.append(txt(256, 172, 'MIX 1–12', size=21, fill=INK, font=DISP))
    b.append(txt(256, 195, 'each mix is an AUX or a GROUP, mono or stereo', size=13.5, fill=INK))
    b.append(txt(256, 220, 'SQ5: 12 mixes · choose each one’s job in Setup', size=13, fill=MUT))
    b.append(arrow(702, 174, 742, 168, stroke=VIOLET, sw=1.9, head=7))
    b.append(arrow(702, 210, 742, 226, stroke=VIOLET, sw=1.9, head=7))
    b.append(rect(746, 142, 254, 44, fill=PAPER2, stroke=LINE, sw=1.2, rx=10))
    b.append(txt(762, 161, 'AUX → leaves the desk', size=13.8, fill=INK, font=MONO, weight='700'))
    b.append(txt(762, 178, 'monitors, feeds, stream trim', size=12.8, fill=MUT))
    b.append(rect(746, 194, 254, 48, fill=PAPER2, stroke=LINE, sw=1.2, rx=10))
    b.append(txt(762, 214, 'GROUP → returns to LR', size=13.8, fill=INK, font=MONO, weight='700'))
    b.append(txt(762, 232, 'a sub-mix with its own processing', size=12.8, fill=MUT))
    # lane 3: FX
    b.append(in_box(266, 62)); b.append(arrow(174, 296, 232, 296, stroke=CORAL, sw=2.2, head=8))
    b.append(rect(236, 266, 106, 60, fill=CORAL_PALE, stroke=CORAL, sw=1.3, rx=10))
    b.append(txt(289, 292, 'FX SEND', size=13.5, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(289, 312, 'copy of channel', size=12, fill=MUT, anchor='middle'))
    b.append(arrow(344, 296, 372, 296, stroke=CORAL, sw=2.2, head=7))
    b.append(rect(376, 264, 220, 64, fill=CORAL_PALE, stroke=CORAL, sw=1.3, rx=10))
    b.append(txt(486, 290, 'FX ENGINE', size=14, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(486, 310, 'reverb · delay · modulation', size=12.5, fill=MUT, anchor='middle'))
    b.append(arrow(598, 296, 622, 296, stroke=CORAL, sw=2.2, head=7))
    b.append(rect(624, 266, 106, 60, fill=CORAL_PALE, stroke=CORAL, sw=1.3, rx=10))
    b.append(txt(677, 292, 'FX RETURN', size=13.5, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(677, 312, 'wet level', size=12, fill=MUT, anchor='middle'))
    b.append(path('M 732 286 C 760 286 760 250 742 226', stroke=CORAL, sw=1.8, fill='none', dash='4 4'))
    b.append(txt(752, 300, 'return goes to LR, a mix,', size=12.6, fill=MUT, font=MONO))
    b.append(txt(752, 316, 'or a matrix', size=12.6, fill=MUT, font=MONO))
    # lane 4: matrix
    b.append(rect(0, 396, 172, 102, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
    b.append(txt(16, 422, 'LR + MIXES', size=14.5, fill=INK, font=MONO, weight='700'))
    b.append(txt(16, 442, '+ FX RETURNS', size=14.5, fill=INK, font=MONO, weight='700'))
    b.append(txt(16, 468, 'No raw input goes', size=13, fill=MUT))
    b.append(txt(16, 486, 'straight to a matrix.', size=13, fill=MUT))
    b.append(arrow(174, 446, 232, 446, stroke=AMBER, sw=2.2, head=8))
    b.append(rect(236, 396, 464, 102, fill=AMBER_PALE, stroke=AMBER, sw=1.4, rx=12))
    b.append(txt(256, 426, 'MATRIX 1–3', size=21, fill=INK, font=DISP))
    b.append(txt(256, 450, 'stereo mixes made from mixes · own fader', size=13.5, fill=INK))
    b.append(txt(256, 476, 'SQ5: 3 stereo matrices. Often a stream or second zone.', size=13, fill='#7A4E06', font=MONO, weight='700'))
    b.append(arrow(702, 446, 742, 446, stroke=AMBER, sw=2.2, head=8))
    b.append(rect(746, 396, 254, 102, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
    b.append(txt(762, 424, 'A separate output', size=14.5, fill=INK, font=MONO, weight='700'))
    b.append(txt(762, 446, 'stream, recording,', size=13, fill=MUT))
    b.append(txt(762, 466, 'lobby, overflow room', size=13, fill=MUT))
    b.append(txt(762, 486, 'set by the patch page', size=12.4, fill=MUT, font=MONO))
    b.append(rect(0, 516, 1000, 44, fill=INK, rx=10))
    b.append(txt(20, 544, 'CONTROL LAYER, NOT AUDIO:', size=13, fill=AMBER_L, font=MONO, weight='700'))
    b.append(txt(282, 544, 'DCAs move member faders.  Mute groups mute members.  Scenes store settings.  None carries sound.', size=13.5, fill=WHITE))
    return fig(1000, 560, ''.join(b))


def pre_post():
    b = []
    b.append(rect(0, 0, 1000, 236, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(24, 32, 'WHERE A SEND TAPS THE CHANNEL', size=15, fill=INK, font=MONO, weight='700', ls=0.6))
    # dry path
    b.append(rect(24, 66, 96, 52, fill=WHITE, stroke=TEAL, sw=1.5, rx=10))
    b.append(txt(72, 97, 'INPUT', size=13.5, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(arrow(122, 92, 152, 92, stroke=TEAL, sw=2.2, head=7))
    b.append(rect(156, 62, 150, 60, fill=TEAL_PALE, stroke=TEAL, sw=1.4, rx=10))
    b.append(txt(231, 88, 'PROCESSING', size=14, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(231, 108, 'HPF · gate · EQ · comp', size=12.5, fill=MUT, anchor='middle'))
    b.append(line(306, 92, 690, 92, stroke=TEAL, sw=2.4))
    b.append(rect(430, 62, 84, 60, fill=WHITE, stroke=INK, sw=1.6, rx=10))
    b.append(txt(472, 88, 'FADER', size=13.5, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(472, 108, 'level', size=12, fill=MUT, anchor='middle'))
    b.append(arrow(690, 92, 760, 92, stroke=TEAL, sw=2.4, head=8))
    b.append(rect(764, 66, 212, 52, fill=INK, rx=10))
    b.append(txt(782, 88, 'MAIN LR / MIX', size=13.5, fill=WHITE, font=MONO, weight='700'))
    b.append(txt(782, 107, 'the dry signal continues', size=12, fill=DARK_MUT))
    # pre tap
    b.append(circle(350, 92, 6, fill=AMBER))
    b.append(path('M 350 98 L 350 154', stroke=AMBER, sw=2.4, fill='none'))
    b.append(arrow(350, 154, 350, 162, stroke=AMBER, sw=2.2, head=7))
    b.append(rect(262, 164, 176, 50, fill=AMBER_PALE, stroke=AMBER, sw=1.4, rx=10))
    b.append(txt(350, 187, 'PRE-FADER SEND', size=13, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(350, 205, 'tap before the fader', size=12, fill='#7A4E06', anchor='middle'))
    # post tap
    b.append(circle(600, 92, 6, fill=VIOLET))
    b.append(path('M 600 98 L 600 154', stroke=VIOLET, sw=2.4, fill='none'))
    b.append(arrow(600, 154, 600, 162, stroke=VIOLET, sw=2.2, head=7))
    b.append(rect(506, 164, 188, 50, fill=VIOLET_PALE, stroke=VIOLET, sw=1.4, rx=10))
    b.append(txt(600, 187, 'POST-FADER SEND', size=13, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(600, 205, 'tap after the fader', size=12, fill='#433891', anchor='middle'))
    b.append(txt(24, 226, 'Moves at the amber tap do not follow the channel fader. Moves at the violet tap do.', size=13, fill=MUT))

    b.append(rect(0, 254, 490, 146, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 284, 'PRE-FADER  ·  “I need it whatever the room does”', size=13.5, fill='#7A4E06', font=MONO, weight='700'))
    b.append(txt(22, 310, 'Use it for stage monitors and monitor wedges. Pulling the house fader', size=13.8, fill=INK))
    b.append(txt(22, 332, 'does not change the monitor level. The player keeps a steady mix.', size=13.8, fill=INK))
    b.append(txt(22, 362, 'Channel fader down 10 dB  →  pre-fader send: no change.', size=13.5, fill='#7A4E06', font=MONO, weight='700'))
    b.append(txt(22, 386, 'Common use: monitors, cue feeds, recording before the fader.', size=13, fill=MUT))

    b.append(rect(510, 254, 490, 146, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(532, 284, 'POST-FADER  ·  “I want the mix to follow the channel”', size=13.5, fill='#433891', font=MONO, weight='700'))
    b.append(txt(532, 310, 'Use it for effects, stream mixes and any copy of the house mix.', size=13.8, fill=INK))
    b.append(txt(532, 332, 'When you turn a channel up or down, its send moves too.', size=13.8, fill=INK))
    b.append(txt(532, 362, 'Channel fader down 10 dB  →  post-fader send: −10 dB too.', size=13.5, fill='#433891', font=MONO, weight='700'))
    b.append(txt(532, 386, 'Common use: reverb sends, stream trim base, recording after the fader.', size=13, fill=MUT))
    return fig(1000, 400, ''.join(b))


def fx_flow():
    b = []
    b.append(rect(0, 0, 1000, 216, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(24, 32, 'SEND → EFFECT → RETURN', size=15, fill=INK, font=MONO, weight='700', ls=0.6))
    b.append(rect(24, 70, 136, 58, fill=INK, rx=10))
    b.append(txt(92, 95, 'CHANNEL', size=13.5, fill=WHITE, font=MONO, weight='700', anchor='middle'))
    b.append(txt(92, 114, 'the dry voice', size=12, fill=DARK_MUT, anchor='middle'))
    b.append(flowpath('M 162 92 L 800 92', TEAL, 2.6))
    b.append(txt(320, 80, 'DRY SIGNAL  ·  always stays in the mix', size=13.5, fill='#075756', font=MONO, weight='700'))
    b.append(rect(804, 64, 172, 56, fill=TEAL_PALE, stroke=TEAL, sw=1.4, rx=10))
    b.append(txt(890, 88, 'MAIN LR / MIX', size=13, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(890, 106, 'the audience hears it', size=11.8, fill=MUT, anchor='middle'))
    b.append(circle(210, 92, 5.5, fill=CORAL))
    b.append(path('M 210 98 L 210 146', stroke=CORAL, sw=2.4, fill='none'))
    b.append(txt(222, 128, 'FX SEND', size=12.5, fill=CORAL, font=MONO, weight='700'))
    b.append(flowpath('M 210 146 L 270 146', CORAL, 2.4))
    b.append(rect(274, 120, 170, 52, fill=CORAL_PALE, stroke=CORAL, sw=1.4, rx=10))
    b.append(txt(359, 144, 'FX ENGINE', size=13.5, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(359, 162, 'reverb · delay · modulation', size=11.8, fill=MUT, anchor='middle'))
    b.append(flowpath('M 446 146 L 494 146', CORAL, 2.4))
    b.append(rect(498, 120, 150, 52, fill=CORAL_PALE, stroke=CORAL, sw=1.4, rx=10))
    b.append(txt(573, 144, 'FX RETURN', size=13.5, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(573, 162, 'wet level control', size=11.8, fill=MUT, anchor='middle'))
    b.append(flowpath('M 650 140 C 720 140 720 116 800 110', CORAL, 2.2))
    b.append(txt(678, 182, 'return to LR ... or to a chosen mix only', size=12.6, fill=MUT, font=MONO))
    b.append(txt(24, 202, 'The send is a copy. Turning it up adds effect, not more dry voice. The dry path never leaves.', size=13, fill=MUT))

    b.append(rect(0, 236, 620, 208, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 266, 'REVERB  ·  what happens after a short sound', size=14.5, fill=INK, font=MONO, weight='700', ls=0.4))
    gx0, gx1, gy, gh = 50, 590, 372, 70
    b.append(line(gx0, gy, gx1, gy, stroke=INK, sw=1.2))
    b.append(line(86, gy, 86, gy - 56, stroke=TEAL, sw=4))
    b.append(txt(86, gy - 68, 'dry', size=12.5, fill=TEAL, font=MONO, weight='700', anchor='middle'))
    b.append(txt(124, gy - 8, 'pre-delay', size=12, fill=MUT, font=MONO, anchor='middle'))
    pts = []
    for i in range(1, 150):
        t = i / 149
        x = 152 + t * 430
        y = gy - 46 * math.exp(-t * 3.8) * (0.86 + 0.14 * math.sin(t * 70))
        pts.append(f'{fmt(x)} {fmt(y)}')
    b.append(path('M 152 ' + str(gy) + ' L ' + ' L '.join(pts) + f' L {152 + 430} {gy} Z', fill=AMBER, stroke='none', opacity=0.2))
    b.append(path('M ' + ' L '.join(pts), stroke=AMBER, sw=3))
    b.append(line(152, gy, 152, gy - 46, stroke=AMBER, sw=3.5))
    b.append(txt(166, 304, 'early reflections → tail', size=12.5, fill='#8A5A08', font=MONO, weight='700'))
    b.append(line(360, gy, 360, gy - 62, stroke=CORAL, sw=1.3, dash='4 4'))
    b.append(txt(368, gy - 56, 'decay (RT60)', size=12.2, fill=CORAL, font=MONO, weight='700'))
    b.append(txt(22, 402, 'Decay: how long the space rings.  Pre-delay: gap before the tail.  Return: how much wet sound.', size=12.8, fill=MUT))
    b.append(txt(22, 426, 'Long decay = big hall and blend. Short decay = tight, clear, dry.', size=12.8, fill=INK))

    b.append(rect(640, 236, 360, 208, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(662, 266, 'DELAY  ·  repeats you can count', size=14.5, fill=INK, font=MONO, weight='700', ls=0.4))
    b.append(line(662, 372, 978, 372, stroke=INK, sw=1.2))
    for i in range(4):
        x = 688 + i * 72
        h = 54 * (0.64 ** i) + 4
        b.append(rect(x - 3, 372 - h, 6, h, fill=[TEAL, AMBER, AMBER, AMBER][i], rx=3))
        b.append(txt(x, 388, f'{i + 1}', size=12, fill=MUT, font=MONO, anchor='middle'))
    b.append(txt(662, 290, 'Delay time = gap between repeats.', size=12.6, fill=INK))
    b.append(txt(662, 307, 'Feedback = how many repeats return.', size=12.6, fill=INK))
    b.append(txt(662, 412, 'Low feedback: one or two echoes.', size=12.2, fill=MUT))
    b.append(txt(662, 428, 'High feedback: a long trail of echoes.', size=12.2, fill=MUT))
    return fig(1000, 444, ''.join(b))


def mix_stage():
    b = []
    b.append(rect(0, 0, 588, 432, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 30, 'THE SOUND STAGE  ·  seen from above', size=15, fill=INK, font=MONO, weight='700'))
    b.append(txt(22, 52, 'Place each sound left or right, near or far.', size=13.5, fill=MUT))
    # arcs
    for r, op in ((150, 0.8), (196, 0.45), (242, 0.25)):
        b.append(f'<path d="M {294 - r} 390 A {r} {r} 0 0 1 {294 + r} 390" fill="none" stroke="{LINE}" stroke-width="1.4" stroke-dasharray="4 6" opacity="{op}"/>')
    b.append(line(70, 390, 518, 390, stroke=INK, sw=1.2))
    b.append(circle(294, 398, 16, fill=INK))
    b.append(txt(294, 403, 'ears', size=10.5, fill=WHITE, font=MONO, weight='700', anchor='middle'))
    b.append(txt(70, 422, 'LEFT', size=13, fill=MUT, font=MONO, weight='700'))
    b.append(txt(294, 422, 'CENTRE', size=13, fill=MUT, font=MONO, weight='700', anchor='middle'))
    b.append(txt(518, 422, 'RIGHT', size=13, fill=MUT, font=MONO, weight='700', anchor='end'))
    dots = [
        (294, 262, 'KICK · BASS', AMBER, 'middle', 0, 14),
        (294, 188, 'LEAD VOCAL', CORAL, 'middle', 0, -14),
        (196, 182, 'KEYS', VIOLET, 'middle', 0, 14),
        (132, 150, 'BV 1', TEAL, 'start', 12, -8),
        (456, 150, 'BV 2', TEAL, 'end', -12, -8),
        (458, 240, 'CYMBALS', AMBER, 'middle', 0, 14),
        (294, 100, 'ROOM MICS', MUT, 'middle', 0, -10),
    ]
    for x, y, lab, col, anc, dx, dy in dots:
        b.append(circle(x, y, 11, fill=col, stroke=WHITE, sw=1.5))
        b.append(txt(x + dx, y + dy, lab, size=12.5, fill=col if col != AMBER else '#8A5A08', font=MONO, weight='700', anchor=anc if anc != 'middle' else 'middle'))
    b.append(txt(22, 386, 'near', size=12, fill=MUT, font=MONO))
    b.append(txt(566, 386, 'far', size=12, fill=MUT, font=MONO, anchor='end'))
    b.append(txt(22, 90, 'PAN = left / right', size=13, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(22, 112, 'DEPTH = level + reverb + tone', size=13, fill='#7A4E06', font=MONO, weight='700'))

    b.append(rect(612, 0, 388, 432, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(634, 30, 'LEVEL IS RELATIVE', size=15, fill=INK, font=MONO, weight='700'))
    b.append(txt(634, 52, 'Build a clear foreground, then support it.', size=13.5, fill=MUT))
    rows = [('LEAD VOICE / SPEECH', 96, CORAL), ('DRUMS + BASS', 80, AMBER), ('KEYS + RHYTHM', 64, VIOLET), ('BVs + PADS', 46, TEAL), ('ROOM + AIR', 24, MUT)]
    for i, (name, w, col) in enumerate(rows):
        y = 92 + i * 54
        b.append(txt(634, y, name, size=12.8, fill=INK, font=MONO, weight='700'))
        b.append(rect(634, y + 9, 310, 16, fill='#E2E8E2', rx=8))
        b.append(rect(634, y + 9, 310 * w / 100, 16, fill=col, rx=8, opacity=0.85))
    b.append(txt(634, 380, 'The lead is not always loudest. It must be clearest.', size=12.8, fill=INK))
    b.append(txt(634, 404, 'Give each layer its own level, place and tone.', size=12.8, fill=MUT))
    return fig(1000, 432, ''.join(b))


def width_layers():
    b = []
    b.append(rect(0, 0, 486, 438, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 30, 'THREE WAYS TO MAKE WIDTH', size=15, fill=INK, font=MONO, weight='700'))
    b.append(txt(22, 66, '1 · Pan different sources', size=14, fill=TEAL, font=MONO, weight='700'))
    b.append(line(42, 110, 444, 110, stroke=LINE, sw=3))
    for x, lab in ((70, 'KEYS L'), (243, 'LEAD C'), (416, 'KEYS R')):
        b.append(circle(x, 110, 10, fill=TEAL if x != 243 else CORAL))
        b.append(txt(x, 94, lab, size=12, fill=MUT, font=MONO, anchor='middle'))
    b.append(txt(22, 140, 'Put different sounds in different places.', size=13.2, fill=MUT))
    b.append(txt(22, 184, '2 · Use a true stereo source', size=14, fill=VIOLET, font=MONO, weight='700'))
    b.append(path(wave(42, 230, 222, 22, 1.8), stroke=TEAL, sw=3.2))
    b.append(txt(42, 258, 'left', size=12, fill=TEAL, font=MONO))
    b.append(path(wave(256, 444, 222, 22, 2.6, phase=0.2), stroke=AMBER, sw=2.8, dash='7 5'))
    b.append(txt(444, 258, 'right · different', size=12, fill='#8A5A08', font=MONO, anchor='end'))
    b.append(txt(22, 282, 'Two inputs, two signals. Not one signal copied.', size=13.2, fill=MUT))
    b.append(txt(22, 326, '3 · Space two mics apart', size=14, fill=AMBER, font=MONO, weight='700'))
    for x in (80, 190):
        b.append(rect(x - 13, 354, 26, 40, fill=WHITE, stroke=AMBER, sw=1.6, rx=8))
        b.append(circle(x, 374, 7, fill=AMBER))
    b.append(path('M 30 360 C 80 344 190 398 250 376', stroke=TEAL, sw=2.2, fill='none'))
    b.append(txt(278, 372, 'Two mics hear slightly', size=12.2, fill=MUT))
    b.append(txt(278, 388, 'different sound.', size=12.2, fill=MUT))
    b.append(txt(22, 414, 'Mono check: listen in one earbud.', size=12.4, fill=CORAL, font=MONO, weight='700'))
    b.append(txt(22, 430, 'If a part vanishes, check phase.', size=12.4, fill=CORAL, font=MONO, weight='700'))

    b.append(rect(508, 0, 492, 438, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(530, 30, 'FREQUENCY SLOTS  ·  who owns what', size=15, fill=INK, font=MONO, weight='700'))
    b.append(txt(530, 52, 'Two sounds in the same band can hide each other. This is masking.', size=13.3, fill=MUT))
    zones = [(20, 150, 'SUB + BASS', 'kick, bass, low toms', AMBER, '#F1D6A6'),
             (150, 400, 'LOW MID', 'body of voices and drums', CORAL, '#F2C9B9'),
             (400, 2000, 'MID', 'vocals, keys, snare', VIOLET, '#DFDBF4'),
             (2000, 5000, 'HIGH MID', 'presence, attack, bite', TEAL, '#CBE3DC'),
             (5000, 20000, 'HIGH', 'air, cymbals, “sss”', TEAL, '#B6D6CD')]
    bx0, bx1 = 706, 978
    for i, (lo, hi, name, ex, col, pale) in enumerate(zones):
        y = 76 + i * 56
        xa = logx(lo, 20, 20000, bx0, bx1)
        xb = logx(hi, 20, 20000, bx0, bx1)
        b.append(rect(xa, y + 6, max(xb - xa, 4), 30, fill=pale, stroke=col, sw=1, rx=6))
        b.append(txt(530, y + 17, name, size=12, fill=INK, font=MONO, weight='700'))
        b.append(txt(530, y + 32, ex, size=11, fill=MUT))
    b.append(freq_axis(bx0, bx1, 360, 20, 20000, ticks=(50, 100, 200, 500, 1000, 2000, 5000, 10000), size=11.5))
    b.append(txt(530, 408, 'Choose one owner per slot. Cut a little on the other to make room.', size=13.2, fill=INK))
    b.append(txt(530, 428, 'Low end stays in the centre: one strong source below 100 Hz.', size=12.4, fill=MUT))
    return fig(1000, 438, ''.join(b))


def dyn_in_mix():
    b = []
    cards = [
        (0, 'BUS COMPRESSION', 'GLUE', CORAL,
         ['A gentle compressor across a', 'group or the mix. It ties the', 'parts together.'],
         ['Start near 2:1. Aim for 1–3 dB', 'of gain reduction on loud parts.']),
        (340, 'PARALLEL COMPRESSION', 'PUNCH + DETAIL', VIOLET,
         ['Blend the dry signal with a', 'heavily compressed copy of the', 'same sound.'],
         ['Keep the dry fader up. Bring the', 'crushed copy in slowly until it', 'feels fuller.']),
        (680, 'SIDECHAIN DUCKING', 'ONE LOWERS ANOTHER', AMBER,
         ['One signal controls the', 'compressor on another. Music', 'dips when speech starts.'],
         ['Set the threshold so the dip is', 'small. The listener should not', 'hear the music pump.']),
    ]
    for x, title, tag, col, text1, text2 in cards:
        b.append(rect(x, 0, 304, 372, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
        b.append(txt(x + 20, 28, tag, size=12.5, fill=col if col != AMBER else '#8A5A08', font=MONO, weight='700', ls=0.4))
        b.append(txt(x + 20, 62, title, size=17, fill=INK, font=DISP))
    # A: bus comp
    for i in range(3):
        yy = 108 + i * 26
        b.append(circle(34, yy, 6, fill=TEAL))
        b.append(path(f'M 40 {yy} C 92 {yy} 100 170 130 170', stroke=TEAL, sw=2, fill='none'))
    b.append(rect(134, 148, 84, 44, fill=TEAL, rx=9))
    b.append(txt(176, 168, 'GROUP', size=12, fill=WHITE, font=MONO, weight='700', anchor='middle'))
    b.append(txt(176, 183, 'COMP 2:1', size=10.5, fill=WHITE, anchor='middle'))
    b.append(arrow(220, 170, 262, 170, stroke=TEAL, sw=2.2, head=7))
    b.append(txt(270, 176, 'LR', size=13, fill=TEAL, font=MONO, weight='700'))
    # B: parallel
    b.append(line(372, 150, 630, 150, stroke=MUT, sw=2, dash='5 5'))
    b.append(txt(372, 138, 'DRY', size=11.5, fill=MUT, font=MONO, weight='700'))
    b.append(path('M 470 152 L 470 186', stroke=VIOLET, sw=2, fill='none'))
    b.append(rect(410, 186, 122, 42, fill=VIOLET_PALE, stroke=VIOLET, sw=1.3, rx=9))
    b.append(txt(471, 205, 'COMP 8:1', size=12, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(471, 220, 'crushed copy', size=10.8, fill=MUT, anchor='middle'))
    b.append(arrow(534, 206, 588, 170, stroke=VIOLET, sw=2, head=7))
    b.append(circle(612, 164, 9, fill=INK))
    b.append(txt(612, 168, '+', size=13, fill=WHITE, font=MONO, weight='700', anchor='middle'))
    b.append(arrow(622, 164, 650, 164, stroke=INK, sw=2, head=7))
    # C: sidechain
    b.append(rect(708, 100, 112, 40, fill=CORAL_PALE, stroke=CORAL, sw=1.3, rx=9))
    b.append(txt(764, 125, 'SPEECH', size=12, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(arrow(764, 142, 764, 164, stroke=CORAL, sw=2, head=6))
    b.append(rect(890, 100, 74, 40, fill=AMBER_PALE, stroke=AMBER, sw=1.3, rx=9))
    b.append(txt(927, 125, 'MUSIC', size=12, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(path('M 927 142 L 927 160 L 800 160 L 800 176', stroke=AMBER, sw=2, fill='none'))
    b.append(rect(708, 178, 256, 76, fill=WHITE, stroke=LINE, sw=1, rx=9))
    b.append(path('M 722 214 C 760 214 760 200 800 200 C 830 200 836 236 876 236 C 904 236 910 214 950 214', stroke=AMBER, sw=2.6, fill='none'))
    b.append(txt(722, 194, 'music level dips under speech', size=11.5, fill=MUT, font=MONO))
    for x, _, _, _, text1, text2 in cards:
        for i, ln in enumerate(text1):
            b.append(txt(x + 20, 282 + i * 17, ln, size=12.2, fill=INK))
        for i, ln in enumerate(text2):
            b.append(txt(x + 20, 338 + i * 13, ln, size=11.4, fill=MUT))
    b.append(rect(0, 386, 1000, 40, fill=INK, rx=10))
    b.append(txt(20, 411, 'ORDER MATTERS:', size=12.5, fill=AMBER_L, font=MONO, weight='700'))
    b.append(txt(168, 411, 'set clean gain first. A compressor cannot undo clipping, and it makes clipping worse if pushed.', size=13, fill=WHITE))
    return fig(1000, 438, ''.join(b))


def meters_concept():
    b = []
    b.append(rect(0, 0, 480, 436, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 30, 'PEAK METER  ·  dBFS', size=15, fill=INK, font=MONO, weight='700'))
    b.append(txt(22, 52, 'Shows the tallest single sample.', size=13.5, fill=MUT))
    mx, my0, my1 = 58, 92, 360
    def py(v):
        return my0 + (0 - v) / 60 * (my1 - my0)
    for hi, lo, fill in ((0, -10, '#EBB5A8'), (-10, -18, '#F1D6A6'), (-18, -60, '#C9DFD5')):
        b.append(rect(mx, py(hi), 46, py(lo) - py(hi), fill=fill))
    b.append(rect(mx, my0, 46, my1 - my0, fill='none', stroke=INK, sw=1.4))
    for v, lab in ((0, '0 dBFS  hard ceiling'), (-6, '−6'), (-10, '−10  warning'), (-18, '−18  average'), (-30, '−30'), (-48, '−48')):
        b.append(line(mx + 48, py(v), mx + 58, py(v), stroke=INK if v in (0, -10) else MUT, sw=1.3))
        b.append(txt(mx + 64, py(v) + 5, lab, size=13, fill=INK if v in (0, -10, -18) else MUT, font=MONO, weight='700' if v in (0, -10) else '400'))
    b.append(rect(mx + 5, py(-17), 36, py(-60) - py(-17), fill=TEAL, opacity=0.78, rx=2))
    b.append(rect(mx + 5, py(-13), 36, py(-17) - py(-13), fill=AMBER, opacity=0.8, rx=1))
    b.append(f'<polygon points="{mx + 23},{my0 - 26} {mx + 14},{my0 - 12} {mx + 32},{my0 - 12}" fill="{CORAL}"/>')
    b.append(txt(mx + 40, my0 - 14, 'true peak can pass 0 dBFS', size=12.5, fill=CORAL, font=MONO, weight='700'))
    b.append(txt(22, 398, 'Keep peaks below the ceiling. Leave room for surprise.', size=13.2, fill=INK))
    b.append(txt(22, 420, 'Aim loud music peaks around −12 to −10 dBFS at the last digital meter.', size=12.4, fill=MUT))

    b.append(rect(520, 0, 480, 436, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(542, 30, 'LOUDNESS  ·  LUFS + LRA', size=15, fill=INK, font=MONO, weight='700'))
    b.append(txt(542, 52, 'Shows how loud the whole programme feels over time.', size=13.5, fill=MUT))
    lx0, lx1, ly = 560, 976, 118
    def lx(v):
        return lx0 + (v + 40) / 40 * (lx1 - lx0)
    b.append(rect(lx(-16), ly - 17, lx(-12) - lx(-16), 34, fill=TEAL_PALE, stroke=TEAL, sw=1.2, rx=5))
    b.append(txt((lx(-16) + lx(-12)) / 2, ly - 24, 'comfort zone', size=11.5, fill=TEAL, font=MONO, weight='700', anchor='middle'))
    for v in (-40, -30, -23, -18, -14, -10, 0):
        b.append(line(lx(v), ly + 17, lx(v), ly + 26, stroke=MUT, sw=1.2))
        b.append(txt(lx(v), ly + 44, str(v), size=12.5, fill=MUT, font=MONO, anchor='middle'))
    b.append(line(lx(-14), ly - 22, lx(-14), ly + 22, stroke=INK, sw=2.5))
    b.append(txt(lx(-14), ly + 72, 'streaming aim ≈ −14 LUFS', size=13.5, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(542, 232, 'LUFS = average loudness, adjusted for how ears hear.', size=13.4, fill=INK))
    b.append(txt(542, 256, 'LRA = loudness range: how far quiet to loud swings.', size=13.4, fill=INK))
    b.append(txt(542, 290, 'QUIET — LOUD RANGE (LRA)', size=12, fill=MUT, font=MONO, weight='700'))
    b.append(rect(560, 304, 380, 20, fill='#E2E8E2', rx=10))
    b.append(rect(600, 304, 250, 20, fill=AMBER, rx=10, opacity=0.8))
    b.append(line(600, 298, 600, 330, stroke=INK, sw=1.6)); b.append(line(850, 298, 850, 330, stroke=INK, sw=1.6))
    b.append(txt(600, 344, 'quietest', size=11.5, fill=MUT, font=MONO, anchor='middle'))
    b.append(txt(850, 344, 'loudest', size=11.5, fill=MUT, font=MONO, anchor='middle'))
    b.append(txt(542, 384, 'Peak meters protect the equipment.', size=13.6, fill='#7A4E06', font=MONO, weight='700'))
    b.append(txt(542, 408, 'Loudness meters protect the listener.', size=13.6, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(542, 428, 'Use both: one keeps you out of trouble, the other keeps you comfortable.', size=12, fill=MUT))
    return fig(1000, 436, ''.join(b))


def room_vs_stream():
    b = []
    b.append(rect(0, 0, 486, 424, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(rect(0, 0, 486, 7, fill=AMBER, rx=3))
    b.append(txt(24, 38, 'IN THE ROOM', size=16, fill='#8A5A08', font=MONO, weight='700', ls=1))
    b.append(txt(24, 68, 'You hear the speakers + the room + the people.', size=14.5, fill=INK))
    steps = [('1', 'Sources and microphones', 'voices, drums, keys, bass'), ('2', 'House mix (MAIN LR)', 'mixed, panned, amplified'),
             ('3', 'Speakers and subwoofer', 'sound fills the air'), ('4', 'Room + congregation', 'reflections, bodies, singing')]
    for i, (n, title, sub) in enumerate(steps):
        y = 92 + i * 64
        b.append(circle(40, y + 20, 15, fill=AMBER))
        b.append(txt(40, y + 25, n, size=13, fill=INK, font=MONO, weight='700', anchor='middle'))
        b.append(rect(66, y, 396, 46, fill=WHITE, stroke=LINE, sw=1, rx=10, opacity=0.72))
        b.append(txt(82, y + 20, title, size=14, fill=INK, font=MONO, weight='700'))
        b.append(txt(82, y + 37, sub, size=12.8, fill=MUT))
        if i < 3:
            b.append(arrow(40, y + 38, 40, y + 60, stroke=AMBER, sw=1.8, head=5))
    b.append(txt(24, 372, 'Adds space, bass and audience. Hides small faults.', size=13.8, fill='#7A4E06', font=MONO, weight='700'))
    b.append(txt(24, 396, 'The room flatters the mix, even a clipped one.', size=13.2, fill=MUT))

    b.append(rect(514, 0, 486, 424, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(rect(514, 0, 486, 7, fill=TEAL, rx=3))
    b.append(txt(538, 38, 'ON THE STREAM', size=16, fill=TEAL, font=MONO, weight='700', ls=1))
    b.append(txt(538, 68, 'The viewer hears only what the mix sends.', size=14.5, fill=INK))
    steps = [('1', 'Selected mix or matrix', 'no room, no audience', CORAL), ('2', 'Output level + cable', 'gain, Line/Mic, headroom', CORAL),
             ('3', 'Interface + encoder', 'level, compression, latency', AMBER), ('4', 'Phone or headphones', 'small speakers lose bass', TEAL)]
    for i, (n, title, sub, col) in enumerate(steps):
        y = 92 + i * 64
        b.append(circle(554, y + 20, 15, fill=col))
        b.append(txt(554, y + 25, n, size=13, fill=WHITE if col != AMBER else INK, font=MONO, weight='700', anchor='middle'))
        b.append(rect(580, y, 396, 46, fill=WHITE, stroke=LINE, sw=1, rx=10, opacity=0.72))
        b.append(txt(596, y + 20, title, size=14, fill=INK, font=MONO, weight='700'))
        b.append(txt(596, y + 37, sub, size=12.8, fill=MUT))
        if i < 3:
            b.append(arrow(554, y + 38, 554, y + 60, stroke=TEAL, sw=1.8, head=5))
    b.append(txt(538, 372, 'No room sound. No visual cue. No second chance.', size=13.8, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(538, 396, 'Every jump, gap and clipped peak is easy to hear.', size=13.2, fill=MUT))
    b.append(circle(500, 184, 18, fill=INK))
    b.append(txt(500, 189, 'vs', size=13, fill=WHITE, font=MONO, weight='700', anchor='middle'))
    return fig(1000, 424, ''.join(b))


def room_acoustics():
    b = []
    b.append(rect(0, 0, 610, 406, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 30, 'WHAT REACHES THE EARS', size=15, fill=INK, font=MONO, weight='700'))
    b.append(txt(22, 52, 'Direct sound arrives first. Reflections arrive later.', size=13.5, fill=MUT))
    # room
    b.append(rect(36, 74, 538, 232, fill=WHITE, stroke=INK, sw=1.6))
    b.append(rect(70, 202, 40, 64, fill=INK, rx=6))
    b.append(circle(90, 226, 13, fill=AMBER)); b.append(circle(90, 248, 10, fill=AMBER))
    b.append(txt(90, 290, 'speaker', size=12, fill=MUT, font=MONO, anchor='middle'))
    # listener
    b.append(circle(520, 206, 12, fill=INK)); b.append(path('M 500 236 C 500 216 540 216 540 236 Z', fill=INK))
    b.append(txt(520, 290, 'listener', size=12, fill=MUT, font=MONO, anchor='middle'))
    # direct
    b.append(flowpath('M 114 226 L 506 214', TEAL, 3))
    b.append(txt(250, 210, 'direct sound', size=12.5, fill='#075756', font=MONO, weight='700'))
    # reflections
    b.append(path('M 114 220 L 300 78 L 506 208', stroke=AMBER, sw=2, fill='none', dash='6 5'))
    b.append(path('M 114 244 L 284 302 L 506 226', stroke=AMBER, sw=2, fill='none', dash='6 5'))
    b.append(txt(302, 102, 'ceiling reflection', size=12, fill='#8A5A08', font=MONO, weight='700'))
    b.append(txt(300, 320, 'floor / wall reflection', size=12, fill='#8A5A08', font=MONO, weight='700'))
    # reverb tail hints
    for i in range(5):
        b.append(f'<path d="M {420 + i * 18} {180 - i * 8} C {450 + i * 14} 200 {450 + i * 14} 232 {420 + i * 18} {250 + i * 6}" fill="none" stroke="{CORAL}" stroke-width="1.4" opacity="{0.55 - i * 0.09}" stroke-dasharray="3 5"/>')
    b.append(txt(22, 344, 'Direct = first and clearest.  Early reflections (< 50 ms) colour the tone.', size=13.3, fill=INK, font=MONO, weight='700'))
    b.append(txt(22, 368, 'Reverb tail = thousands of later reflections blurred together.', size=13.3, fill=INK))
    b.append(txt(22, 392, 'RT60 = time for the tail to fall by 60 dB. A long RT60 blurs speech.', size=13.3, fill=MUT))

    b.append(rect(630, 0, 370, 406, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(652, 30, 'LOW END & TREATMENT', size=15, fill=INK, font=MONO, weight='700'))
    b.append(txt(652, 52, 'Low notes bounce between walls.', size=13.5, fill=MUT))
    for i in range(2):
        y = 92 + i * 42
        b.append(line(664, y, 966, y, stroke=INK, sw=1.4))
        b.append(path(wave(664, 966, y + 18, 12, 4.0, phase=0.0 if i == 0 else 0.25), stroke=TEAL, sw=2.4))
    b.append(txt(652, 182, 'At some seats waves add (boom).', size=12.6, fill=INK))
    b.append(txt(652, 198, 'At others they cancel (thin).', size=12.6, fill=INK))
    treat = [('ABSORB', ['Soft panels, curtains and carpets soak', 'up reflections, mostly high and mid.'], TEAL),
             ('DIFFUSE', ['Angled or shaped surfaces scatter sound', 'and keep the room lively.'], VIOLET),
             ('MOVE', ['Shift speakers or seats. Fix the worst', 'low-frequency spot first.'], AMBER)]
    for i, (name, desc, col) in enumerate(treat):
        y = 206 + i * 62
        b.append(rect(652, y, 326, 56, fill=WHITE, stroke=LINE, sw=1, rx=9, opacity=0.72))
        b.append(rect(652, y, 5, 56, fill=col, rx=2))
        b.append(txt(668, y + 18, name, size=12.5, fill=INK, font=MONO, weight='700'))
        b.append(txt(668, y + 34, desc[0], size=11.1, fill=MUT))
        b.append(txt(668, y + 48, desc[1], size=11.1, fill=MUT))
    b.append(txt(652, 396, 'EQ cannot fix a room mode at every seat.', size=12.2, fill=CORAL, font=MONO, weight='700'))
    return fig(1000, 406, ''.join(b))


def speakers_feedback():
    b = []
    b.append(rect(0, 0, 1000, 214, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 30, 'COVERAGE  ·  put clear sound on every seat', size=15, fill=INK, font=MONO, weight='700'))
    # room top strip
    b.append(rect(30, 58, 430, 132, fill=WHITE, stroke=INK, sw=1.4))
    b.append(rect(44, 140, 46, 40, fill=INK, rx=5))
    b.append(txt(38, 76, 'main speaker', size=12.6, fill=MUT, font=MONO))
    b.append(f'<polygon points="92,120 300,76 300,172 92,138" fill="{AMBER}" opacity="0.25"/>')
    b.append(flowpath('M 94 128 L 296 90', AMBER, 1.8))
    b.append(flowpath('M 94 132 L 296 154', AMBER, 1.8))
    for i in range(3):
        x = 170 + i * 84
        b.append(rect(x, 86, 58, 26, fill=TEAL_PALE, stroke=TEAL, sw=1.2, rx=6))
        b.append(circle(x + 29, 126, 9, fill=TEAL_PALE, stroke=TEAL, sw=1))
    b.append(txt(245, 182, 'aim at the seats, not the walls', size=12.6, fill=MUT, font=MONO, anchor='middle'))
    # sub + delay notes right
    b.append(rect(486, 58, 492, 56, fill=TEAL_PALE, stroke=TEAL, sw=1.2, rx=10))
    b.append(txt(502, 79, 'SUBWOOFER', size=13, fill=INK, font=MONO, weight='700'))
    b.append(txt(502, 96, 'Low bass is hard to localise. Split it from the tops', size=12.4, fill=MUT))
    b.append(txt(502, 110, 'with a crossover.', size=12.4, fill=MUT))
    b.append(rect(486, 120, 492, 82, fill=VIOLET_PALE, stroke=VIOLET, sw=1.2, rx=10))
    b.append(txt(502, 141, 'DELAY SPEAKER', size=13, fill=INK, font=MONO, weight='700'))
    b.append(txt(502, 158, 'Sound travels about 343 m each second. Delay the rear', size=12.4, fill=MUT))
    b.append(txt(502, 173, 'speaker so its sound arrives with the main sound.', size=12.4, fill=MUT))
    b.append(txt(502, 188, 'Then it supports the front instead of smearing it.', size=12.4, fill=MUT))

    b.append(rect(0, 234, 1000, 232, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 256, 'FEEDBACK  ·  a loop you can break', size=15, fill=INK, font=MONO, weight='700'))
    b.append(txt(22, 277, 'A microphone hears a speaker, the speaker feeds the mic, and the loop grows.', size=13.2, fill=MUT))
    nodes = [(50, 320, 120, 48, 'MIC', TEAL), (260, 320, 120, 48, 'DESK', VIOLET), (470, 320, 120, 48, 'AMPLIFIER', AMBER), (680, 320, 136, 48, 'SPEAKER', CORAL), (860, 320, 116, 48, 'ROOM', MUT)]
    for x, y, w, h, name, col in nodes:
        b.append(rect(x, y, w, h, fill=WHITE, stroke=col, sw=1.8, rx=10))
        b.append(txt(x + w / 2, y + 30, name, size=13.4, fill=INK, font=MONO, weight='700', anchor='middle'))
    for x1, x2 in ((170, 256), (380, 466), (590, 676), (816, 856)):
        b.append(flowpath(f'M {x1} 344 L {x2} 344', CORAL, 2.6))
    b.append(path('M 918 320 L 918 304 Q 918 296 910 296 L 118 296 Q 110 296 110 304 L 110 308', stroke=CORAL, sw=2.2))
    b.append(arrow(110, 304, 110, 318, stroke=CORAL, sw=2.2, head=7))
    b.append(txt(580, 290, 'sound returns to the mic', size=12.2, fill=CORAL, font=MONO, weight='700', anchor='middle'))
    breaks = [('MOVE', ['Move the mic or speaker.', 'Aim sound at the room.'], TEAL),
              ('LOWER', ['Pull the fader down first,', 'then find the ringing mic.'], VIOLET),
              ('CUT', ['Narrow EQ cut at the', 'exact ringing frequency.'], AMBER),
              ('FEWER', ['Close unused mics. Fewer', 'mics = more clean gain.'], CORAL)]
    for i, (name, desc, col) in enumerate(breaks):
        x = 34 + i * 240
        b.append(rect(x, 388, 220, 64, fill=WHITE, stroke=LINE, sw=1, rx=9))
        b.append(rect(x, 388, 5, 64, fill=col, rx=2))
        b.append(txt(x + 16, 407, name, size=12.4, fill=INK, font=MONO, weight='700'))
        b.append(txt(x + 16, 424, desc[0], size=12.2, fill=MUT))
        b.append(txt(x + 16, 440, desc[1], size=12.2, fill=MUT))
    return fig(1000, 466, ''.join(b))


def stream_chain():
    b = []
    boxes = [
        ('MIX BUS', 'main mix + trims'),
        ('OUTPUT', 'master fader · socket'),
        ('INTERFACE', 'line / mic · gain'),
        ('ENCODER', 'ATEM or computer'),
        ('PLATFORM', 'YouTube / Zoom'),
        ('VIEWER', 'phone / headphones'),
    ]
    w, gap = 142, 24
    for i, (name, sub) in enumerate(boxes):
        x = i * (w + gap)
        col = [TEAL, TEAL, AMBER, CORAL, VIOLET, TEAL][i]
        b.append(rect(x, 62, w, 96, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
        b.append(rect(x, 62, w, 6, fill=col, rx=3))
        b.append(txt(x + w / 2, 102, name, size=15, fill=INK, font=DISP, anchor='middle'))
        b.append(txt(x + w / 2, 135, sub, size=12.2, fill=MUT, anchor='middle'))
        if i < len(boxes) - 1:
            b.append(flowpath(f'M {x + w + 2} 110 L {x + w + gap - 3} 110', MUT, 2.2))
    b.append(txt(0, 30, 'ONE STREAM, SIX LINKS', size=15, fill=INK, font=MONO, weight='700', ls=0.6))
    b.append(txt(1000, 30, 'every link can add gain, delay or a limit', size=13, fill=MUT, anchor='end'))
    # gain zones row
    cards = [(0, 'ANALOGUE', ['dBu = voltage. Pro line is +4 dBu;', 'consumer line is about −10 dBV.'], TEAL, TEAL_PALE),
             (340, 'CONVERTER', ['The A/D sets the digital level.', 'Too hot at the input clips', 'before any fader can help.'], CORAL, CORAL_PALE),
             (680, 'DIGITAL', ['dBFS = numbers. 0 dBFS is the', 'wall. −18 dBFS is a healthy', 'average level.'], AMBER, AMBER_PALE)]
    for x, title, lines_, col, pale in cards:
        b.append(rect(x, 196, 320, 104, fill=pale, stroke=col, sw=1.2, rx=12))
        b.append(txt(x + 18, 226, title, size=13.5, fill=INK, font=MONO, weight='700'))
        for i, ln in enumerate(lines_):
            b.append(txt(x + 18, 250 + i * 18, ln, size=12.8, fill=INK))
    b.append(rect(0, 322, 1000, 74, fill=INK, rx=12))
    b.append(txt(22, 352, 'A FADER CANNOT UN-CLIP A WAVE.', size=13.5, fill=AMBER_L, font=MONO, weight='700'))
    b.append(txt(22, 376, 'If a link clips, turning down later only makes the distortion quieter. Fix the level before the stage that clips.', size=13.2, fill=WHITE))
    return fig(1000, 412, ''.join(b))


def loudness_targets():
    b = []
    b.append(rect(0, 0, 1000, 226, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 30, 'STREAMING LOUDNESS  ·  LUFS INTEGRATED', size=15, fill=INK, font=MONO, weight='700'))
    b.append(txt(22, 52, 'Platforms turn down what is louder than their target. They rarely lift what is too quiet.', size=13.2, fill=MUT))
    x0, x1, ay = 60, 960, 128
    lmin, lmax = -30, -8
    def lx(v):
        return x0 + (v - lmin) / (lmax - lmin) * (x1 - x0)
    b.append(rect(lx(-16), ay - 26, lx(-12) - lx(-16), 52, fill=TEAL_PALE, stroke=TEAL, sw=1.2, rx=6))
    b.append(txt((lx(-16) + lx(-14)) / 2, ay - 4, 'comfort', size=11, fill='#075756', font=MONO, weight='700', anchor='middle'))
    b.append(txt((lx(-16) + lx(-14)) / 2, ay + 11, 'zone', size=11, fill='#075756', font=MONO, weight='700', anchor='middle'))
    b.append(line(x0, ay, x1, ay, stroke=INK, sw=2))
    for v in (-30, -25, -23, -20, -16, -14, -12, -10, -8):
        b.append(line(lx(v), ay, lx(v), ay + 9, stroke=INK, sw=1.3))
        b.append(txt(lx(v), ay + 28, str(v), size=12.5, fill=MUT, font=MONO, anchor='middle'))
    marks = [(-23, 'EBU broadcast', TEAL, 'middle', 0, 74),
             (-16, 'Apple Music', VIOLET, 'start', 6, 74),
             (-16.2, 'podcasts', MUT, 'end', -6, 74),
             (-14, 'YouTube · Spotify', AMBER, 'middle', 0, 92)]
    for v, lab, col, anch, dx, yy in marks:
        b.append(line(lx(v), yy + 4, lx(v), ay - 22, stroke=col, sw=1.4, dash='3 4'))
        b.append(txt(lx(v) + dx, yy, lab, size=11.8, fill=col if col != AMBER else '#8A5A08', font=MONO, weight='700', anchor=anch))
    b.append(line(lx(-14), ay - 20, lx(-14), ay + 20, stroke=INK, sw=2.6))
    b.append(txt(22, 192, 'Streaming aim ≈ −14 LUFS integrated. Keep peaks at −1 dBTP or lower.', size=13.5, fill=INK, font=MONO, weight='700'))
    b.append(txt(22, 214, 'Avoid a huge loudness range. A service can have quiet moments, but speech and music should feel close.', size=12.6, fill=MUT))

    b.append(rect(0, 246, 490, 174, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 276, 'THE PHONE SPEAKER TEST', size=14.5, fill=INK, font=MONO, weight='700'))
    # mini response
    px0, px1, pyt, pyb = 44, 300, 296, 388
    b.append(line(px0, pyb, px1, pyb, stroke=INK, sw=1.2))
    b.append(line(px0, pyt, px0, pyb, stroke=INK, sw=1.2))
    def ry(f):
        return 36 * (1 / (1 + (300 / f) ** 2)) - 6 * math.exp(-((math.log2(f / 3000)) / 0.8) ** 2)
    pts = []
    for i in range(80):
        f = 30 * (20000 / 30) ** (i / 79)
        x = px0 + (math.log10(f) - math.log10(30)) / (math.log10(20000) - math.log10(30)) * (px1 - px0)
        y = pyb - 6 - ry(f) * 1.7
        pts.append(f'{fmt(x)} {fmt(y)}')
    b.append(path('M ' + ' L '.join(pts), stroke=TEAL, sw=3))
    b.append(txt(px0, 288, 'bass', size=11.5, fill=MUT, font=MONO))
    b.append(txt(px1, 288, 'treble', size=11.5, fill=MUT, font=MONO, anchor='end'))
    b.append(txt(322, 310, 'Phone speakers lose', size=13, fill=INK))
    b.append(txt(322, 330, 'low bass and push', size=13, fill=INK))
    b.append(txt(322, 350, 'presence. Listen on a', size=13, fill=INK))
    b.append(txt(322, 370, 'phone before Sunday.', size=13, fill=INK))

    b.append(rect(510, 246, 490, 174, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(532, 276, 'LOUDNESS RANGE  ·  LRA', size=14.5, fill=INK, font=MONO, weight='700'))
    b.append(txt(532, 302, 'How far the service swings from quiet to loud.', size=13.2, fill=INK))
    b.append(rect(550, 326, 400, 20, fill='#E2E8E2', rx=10))
    b.append(rect(550, 326, 168, 20, fill=TEAL, rx=10, opacity=0.8))
    b.append(rect(718, 326, 130, 20, fill=AMBER, rx=10, opacity=0.8))
    b.append(rect(848, 326, 102, 20, fill=CORAL, rx=10, opacity=0.8))
    b.append(txt(730, 318, 'comfortable', size=11.5, fill='#075756', font=MONO, weight='700', anchor='middle'))
    b.append(txt(900, 318, 'too wide', size=11.5, fill=CORAL, font=MONO, weight='700', anchor='middle'))
    b.append(txt(532, 380, 'Set speech close to music. Ride the level between sections.', size=13, fill=INK))
    b.append(txt(532, 402, 'Do not let a quiet prayer fall below the noise of a phone.', size=12.6, fill=MUT))
    return fig(1000, 420, ''.join(b))


def opener_mix():
    b = []
    for x in range(0, 1001, 50):
        b.append(line(x, 0, x, 310, stroke=DARK_GRID, sw=1))
    for r, op in ((140, 0.8), (190, 0.5), (240, 0.28)):
        b.append(f'<path d="M {500 - r} 280 A {r} {r} 0 0 1 {500 + r} 280" fill="none" stroke="#2D4548" stroke-width="1.6" stroke-dasharray="5 7" opacity="{op}"/>')
    b.append(line(150, 280, 850, 280, stroke='#2D4548', sw=2))
    pts = [(500, 180, 'LEAD', AMBER_L), (500, 236, 'KICK · BASS', WHITE), (372, 168, 'KEYS', '#B6A9F5'),
           (278, 128, 'BV 1', TEAL_L), (722, 128, 'BV 2', TEAL_L), (760, 204, 'CYMBALS', AMBER_L), (500, 76, 'ROOM', DARK_MUT)]
    for x, y, lab, col in pts:
        b.append(circle(x, y, 12, fill=col))
        b.append(txt(x, y - 20, lab, size=13, fill=col, font=MONO, weight='700', anchor='middle'))
    b.append(txt(20, 34, 'PAN', size=14, fill=TEAL_L, font=MONO, weight='700', ls=1.4))
    b.append(txt(20, 56, 'left · centre · right', size=12.5, fill=DARK_MUT, font=MONO))
    b.append(txt(980, 34, 'DEPTH', size=14, fill=AMBER_L, font=MONO, weight='700', ls=1.4, anchor='end'))
    b.append(txt(980, 56, 'near · far', size=12.5, fill=DARK_MUT, font=MONO, anchor='end'))
    b.append(txt(20, 298, 'LEVEL  ·  PAN  ·  DEPTH  ·  SPACE', size=13.5, fill=DARK_MUT, font=MONO, ls=1.2))
    return fig(1000, 310, ''.join(b))
