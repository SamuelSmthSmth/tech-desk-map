"""Figures for routing, the room/stream chapter, and the desk chapter."""
import math
from figlib import *


def bus_family():
    b = []
    # column headers
    b.append(txt(0, 26, 'INPUTS', size=14, fill=MUT, font=MONO, weight='700', ls='1'))
    b.append(txt(240, 26, 'BUSES INSIDE THE SQ5', size=14, fill=MUT, font=MONO, weight='700', ls='1'))
    b.append(txt(790, 26, 'OUTPUTS / PATCH', size=14, fill=MUT, font=MONO, weight='700', ls='1'))

    def in_box(y, h, title, sub):
        return (rect(0, y, 172, h, fill=PAPER2, stroke=LINE, sw=1.2, rx=12) +
                txt(16, y + 28, title, size=15, fill=INK, font=MONO, weight='700') +
                txt(16, y + 48, sub, size=13.5, fill=MUT))
    # lane 1 LR
    b.append(in_box(54, 68, 'CH 1–48', 'input strips'))
    b.append(arrow(174, 88, 236, 88, stroke=TEAL, sw=2, head=8))
    b.append(rect(240, 54, 330, 68, fill=TEAL_PALE, stroke=TEAL, sw=1.4, rx=12))
    b.append(txt(260, 82, 'MAIN LR', size=20, fill=INK, font=DISP))
    b.append(txt(260, 104, 'stereo house mix · all post-fader sends follow it', size=13.5, fill=INK))
    b.append(arrow(572, 88, 786, 88, stroke=TEAL, sw=2, head=8))
    b.append(rect(790, 54, 210, 68, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
    b.append(txt(806, 82, 'House speakers', size=15.5, fill=INK, font=MONO, weight='700'))
    b.append(txt(806, 102, 'DX168 Out 5/6 + AES', size=13.5, fill=MUT))

    # lane 2 mixes
    b.append(in_box(140, 96, 'CH 1–48', 'input strips'))
    b.append(arrow(174, 188, 236, 188, stroke=VIOLET, sw=2, head=8))
    b.append(rect(240, 140, 330, 96, fill=VIOLET_PALE, stroke=VIOLET, sw=1.4, rx=12))
    b.append(txt(260, 170, 'MIX 1–12', size=20, fill=INK, font=DISP))
    b.append(txt(260, 192, 'each mix can be an AUX or a GROUP', size=13.5, fill=INK))
    b.append(txt(260, 216, '8 auxes + 4 groups in your show', size=13.5, fill=MUT))
    b.append(arrow(572, 174, 700, 154, stroke=VIOLET, sw=1.8, head=7))
    b.append(arrow(572, 204, 700, 216, stroke=VIOLET, sw=1.8, head=7))
    b.append(rect(790, 140, 210, 44, fill=PAPER2, stroke=LINE, sw=1.2, rx=10))
    b.append(txt(806, 160, 'AUX → leaves the desk', size=14, fill=INK, font=MONO, weight='700'))
    b.append(txt(806, 176, 'Stage · Band · Studio', size=13.5, fill=MUT))
    b.append(rect(790, 192, 210, 44, fill=PAPER2, stroke=LINE, sw=1.2, rx=10))
    b.append(txt(806, 212, 'GROUP → returns to LR', size=14, fill=INK, font=MONO, weight='700'))
    b.append(txt(806, 228, 'a sub-mix inside the desk', size=13.5, fill=MUT))

    # lane 3 FX
    b.append(in_box(264, 110, 'CH 1–48', 'input strips'))
    b.append(arrow(174, 302, 236, 302, stroke=CORAL, sw=2, head=8))
    b.append(rect(240, 264, 100, 52, fill=CORAL_PALE, stroke=CORAL, sw=1.4, rx=10))
    b.append(txt(290, 286, 'FX SEND', size=14.5, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(290, 305, '1–4 (8 racks)', size=13, fill=MUT, anchor='middle'))
    b.append(arrow(342, 290, 372, 290, stroke=CORAL, sw=2, head=7))
    b.append(rect(374, 264, 238, 52, fill=CORAL_PALE, stroke=CORAL, sw=1.4, rx=10))
    b.append(txt(393, 286, 'FX ENGINE', size=14.5, fill=INK, font=MONO, weight='700'))
    b.append(txt(393, 305, 'reverb · delay · modulation', size=13.5, fill=MUT))
    b.append(arrow(614, 290, 644, 290, stroke=CORAL, sw=2, head=7))
    b.append(rect(646, 264, 116, 52, fill=CORAL_PALE, stroke=CORAL, sw=1.4, rx=10))
    b.append(txt(704, 286, 'FX RETURN', size=14.5, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(704, 305, 'back to a mix', size=13, fill=MUT, anchor='middle'))
    b.append(arrow(764, 276, 786, 208, stroke=CORAL, sw=1.8, head=7, dash='4 4'))
    b.append(txt(790, 254, 'goes to LR, a mix,', size=13.2, fill=MUT, font=MONO))
    b.append(txt(790, 272, 'or a matrix', size=13.2, fill=MUT, font=MONO))

    # lane 4 matrix
    b.append(rect(0, 392, 172, 108, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
    b.append(txt(16, 418, 'LR + MIXES', size=15, fill=INK, font=MONO, weight='700'))
    b.append(txt(16, 438, '+ FX returns', size=15, fill=INK, font=MONO, weight='700'))
    b.append(txt(16, 464, 'No raw inputs go', size=13.5, fill=MUT))
    b.append(txt(16, 482, 'straight to a matrix.', size=13.5, fill=MUT))
    b.append(arrow(174, 446, 236, 446, stroke=AMBER, sw=2, head=8))
    b.append(rect(240, 392, 330, 108, fill=AMBER_PALE, stroke=AMBER, sw=1.4, rx=12))
    b.append(txt(260, 422, 'MATRIX 1–3', size=20, fill=INK, font=DISP))
    b.append(txt(260, 446, 'stereo mixes made from mixes', size=13.5, fill=INK))
    b.append(txt(260, 472, 'STREAM is Matrix 2 in your show.', size=13.5, fill='#7A4E06', font=MONO, weight='700'))
    b.append(arrow(572, 446, 786, 446, stroke=AMBER, sw=2, head=8))
    b.append(rect(790, 392, 210, 108, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
    b.append(txt(806, 420, 'STREAM L/R', size=15.5, fill=INK, font=MONO, weight='700'))
    b.append(txt(806, 442, 'A/B jack → ATEM', size=13.5, fill=MUT))
    b.append(txt(806, 462, 'Matrix 2 stereo', size=13.5, fill=MUT))
    b.append(txt(806, 482, 'master fader', size=13.5, fill=MUT))

    # control layer
    b.append(rect(0, 520, 1000, 48, fill=INK, rx=10))
    b.append(txt(20, 550, 'CONTROL ONLY, NOT AUDIO:', size=13.5, fill=AMBER_L, font=MONO, weight='700', ls='0.8'))
    b.append(txt(252, 550, 'DCA 1–8 move member faders.  MUTE GROUPS 1–8 mute members.  Neither one carries sound.', size=14, fill=WHITE))
    return fig(1000, 570, ''.join(b))


def aux_group_matrix():
    b = []
    cards = [
        (0, 'AUX', 'A COPY FOR SOMEONE ELSE', TEAL, TEAL_PALE),
        (340, 'GROUP', 'A SUB-MIX INSIDE THE DESK', VIOLET, VIOLET_PALE),
        (680, 'MATRIX', 'A MIX MADE FROM MIXES', AMBER, AMBER_PALE),
    ]
    for x, name, tag, col, pale in cards:
        b.append(rect(x, 0, 304, 426, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
        b.append(rect(x, 0, 304, 7, fill=col, rx=3))
        b.append(txt(x + 20, 30, tag, size=13.2, fill=col, font=MONO, weight='700', ls='0.5'))
        b.append(txt(x + 20, 72, name, size=34, fill=INK, font=DISP))
    # AUX
    x = 0
    b.append(rect(x + 18, 96, 268, 148, fill=TEAL_PALE, rx=10))
    for i in range(3):
        yy = 122 + i * 34
        b.append(circle(x + 44, yy, 7, fill=TEAL))
        b.append(line(x + 52, yy, x + 112, yy, stroke=TEAL, sw=2))
    b.append(path(f'M {x + 112} 122 L {x + 112} 190 M {x + 112} 190 L {x + 156} 190', stroke=TEAL, sw=2))
    b.append(rect(x + 158, 166, 86, 48, fill=TEAL, rx=10))
    b.append(txt(x + 201, 186, 'AUX BUS', size=12.5, fill=WHITE, font=MONO, weight='700', anchor='middle'))
    b.append(txt(x + 201, 202, 'mono or stereo', size=11.5, fill=WHITE, anchor='middle'))
    b.append(arrow(x + 246, 190, x + 282, 190, stroke=TEAL, sw=2, head=7))
    b.append(txt(x + 20, 266, 'PRE-FADER · before the fader', size=12.2, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(x + 34, 284, 'for monitors, not for the stream', size=12.2, fill=MUT))
    b.append(txt(x + 20, 308, 'POST-FADER · follows the fader', size=12.2, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(x + 34, 326, 'this is what Studio uses today', size=12.2, fill=MUT))
    b.append(lines(x + 20, 350, ['A copy of chosen channels goes to its', 'own output. House LR does not change.', 'In your church: Stage, Band, Studio.'], size=12.4, lh=18, fill=INK))
    b.append(txt(x + 20, 412, 'STUDIO IS A MONO AUX · ONE CHANNEL', size=11.6, fill=MUT, font=MONO, weight='700'))

    # GROUP
    x = 340
    b.append(rect(x + 18, 96, 268, 148, fill=VIOLET_PALE, rx=10))
    for i in range(3):
        yy = 122 + i * 34
        b.append(circle(x + 42, yy, 7, fill=VIOLET))
        b.append(path(f'M {x + 49} {yy} C {x + 100} {yy} {x + 104} 170 {x + 148} 170', stroke=VIOLET, sw=2))
    b.append(rect(x + 150, 146, 86, 48, fill=VIOLET, rx=10))
    b.append(txt(x + 193, 166, 'GROUP', size=12.5, fill=WHITE, font=MONO, weight='700', anchor='middle'))
    b.append(txt(x + 193, 182, 'bus + processing', size=10.5, fill=WHITE, anchor='middle'))
    b.append(arrow(x + 238, 170, x + 282, 170, stroke=VIOLET, sw=2, head=7))
    b.append(txt(x + 266, 158, 'LR', size=13, fill=VIOLET, font=MONO, weight='700', anchor='middle'))
    b.append(rect(x + 20, 262, 264, 48, fill=VIOLET_PALE, rx=8, opacity=0.65))
    b.append(txt(x + 32, 282, 'SUM', size=12.6, fill=VIOLET, font=MONO, weight='700'))
    b.append(txt(x + 78, 282, 'channels add into one bus.', size=12.4, fill=INK))
    b.append(txt(x + 32, 300, 'Own EQ, compressor and fader.', size=12.4, fill=INK))
    b.append(lines(x + 20, 338, ['Control or process a family of sounds', 'together: drums, vocals, band. Send the', 'group to LR. Four groups exist in your', 'show; they are currently unused.'], size=12.4, lh=18, fill=INK))

    # MATRIX
    x = 680
    b.append(rect(x + 18, 96, 268, 148, fill=AMBER_PALE, rx=10))
    b.append(rect(x + 32, 114, 90, 42, fill=AMBER, rx=9))
    b.append(txt(x + 77, 132, 'MAIN LR', size=12.5, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(x + 77, 148, 'stereo', size=11.5, fill=INK, anchor='middle'))
    b.append(rect(x + 32, 182, 90, 42, fill=AMBER, rx=9))
    b.append(txt(x + 77, 200, 'STUDIO', size=12.5, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(x + 77, 216, 'mono aux', size=11.5, fill=INK, anchor='middle'))
    b.append(arrow(x + 124, 135, x + 154, 160, stroke=AMBER, sw=2, head=7))
    b.append(arrow(x + 124, 203, x + 154, 180, stroke=AMBER, sw=2, head=7))
    b.append(rect(x + 156, 144, 92, 52, fill=INK, rx=10))
    b.append(txt(x + 202, 166, 'STREAM', size=12.5, fill=WHITE, font=MONO, weight='700', anchor='middle'))
    b.append(txt(x + 202, 183, 'Matrix 2', size=11, fill=DARK_MUT, anchor='middle'))
    b.append(arrow(x + 250, 170, x + 280, 170, stroke=AMBER, sw=2, head=7))
    b.append(txt(x + 20, 266, 'NO RAW INPUTS · ONLY MIXES FEED IT', size=12.0, fill='#7A4E06', font=MONO, weight='700'))
    b.append(lines(x + 20, 292, ['A matrix has its own fader, mono or', 'stereo. Matrix 2 is STREAM in your church.', 'It takes LR and Studio, then leaves on the', 'A/B jack for the ATEM. No raw mic enters.'], size=12.2, lh=18, fill=INK))
    return fig(1000, 426, ''.join(b))


def church_routing():
    W, H = 1000, 1100
    b = []
    # inputs
    b.append(rect(0, 0, 470, 268, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(rect(0, 0, 470, 7, fill=TEAL, rx=3))
    b.append(txt(20, 34, 'LOCAL INPUTS  ·  SQ5 BACK PANEL', size=14, fill=TEAL, font=MONO, weight='700', ls='0.6'))
    left = [('L1', 'HH 1', 1), ('L2', 'LEAD', 2), ('L3', 'ANN MC', 3), ('L4', 'PASTOR', 4), ('L16', 'LAPTOP', 16)]
    right = [('L5', 'W1', 17), ('L6', 'W2', 18), ('L7', 'W3', 19), ('L8', 'W4', 20)]
    for i, (port, name, ch) in enumerate(left):
        y = 52 + i * 38
        b.append(rect(18, y, 208, 30, fill='#FFFFFF', stroke=LINE, sw=0.9, rx=7, opacity=0.7))
        b.append(txt(28, y + 20, port, size=13, fill=TEAL, font=MONO, weight='700'))
        b.append(txt(76, y + 20, name, size=13.5, fill=INK, font=MONO, weight='700'))
        b.append(txt(216, y + 20, f'ch {ch}', size=12.5, fill=MUT, font=MONO, anchor='end'))
    for i, (port, name, ch) in enumerate(right):
        y = 52 + i * 38
        b.append(rect(240, y, 212, 30, fill='#FFFFFF', stroke=LINE, sw=0.9, rx=7, opacity=0.7))
        b.append(txt(250, y + 20, port, size=13, fill=TEAL, font=MONO, weight='700'))
        b.append(txt(300, y + 20, name, size=13.5, fill=INK, font=MONO, weight='700'))
        b.append(txt(442, y + 20, f'ch {ch}', size=12.5, fill=MUT, font=MONO, anchor='end'))
    b.append(txt(20, 252, 'Spare: ch 21–40 unpatched. ST1–ST3 and USB: spare / playback.', size=13, fill=MUT))

    b.append(rect(520, 0, 480, 268, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(rect(520, 0, 480, 7, fill=AMBER, rx=3))
    b.append(txt(540, 34, 'DX168 STAGE BOX', size=14, fill='#8A5A08', font=MONO, weight='700', ls='0.4'))
    b.append(txt(980, 34, 'SLink 1–11 → ch 5–15', size=12.4, fill='#8A5A08', font=MONO, weight='700', anchor='end'))
    dx_items = [('In 1', 'KICK', 5), ('In 2', 'KEYS', 6), ('In 3', 'BV 1', 7), ('In 4', 'BV 2', 8), ('In 5', 'BV 3', 9),
                ('In 6', 'KONGA', 10), ('In 7', 'TOMB', 11), ('In 8', 'SNARE', 12), ('In 9', 'BASS', 13), ('In 10', 'T_DRUM', 14), ('In 11', 'DRUM2', 15)]
    for i, (port, name, ch) in enumerate(dx_items):
        colx = 540 if i < 6 else 760
        row = i if i < 6 else i - 6
        y = 52 + row * 31
        b.append(rect(colx, y, 212, 27, fill='#FFFFFF', stroke=LINE, sw=0.9, rx=7, opacity=0.7))
        b.append(txt(colx + 10, y + 18, port, size=12.5, fill='#8A5A08', font=MONO, weight='700'))
        b.append(txt(colx + 64, y + 18, name, size=13, fill=INK, font=MONO, weight='700'))
        b.append(txt(colx + 200, y + 18, f'ch {ch}', size=12, fill=MUT, font=MONO, anchor='end'))
    b.append(txt(540, 254, 'One Cat5e cable carries all 11 mics and four outputs to the stage.', size=13, fill=MUT))

    # channel bar
    b.append(arrow(150, 268, 150, 294, stroke=INK, sw=2, head=7))
    b.append(arrow(760, 268, 760, 294, stroke=INK, sw=2, head=7))
    b.append(rect(0, 298, 1000, 48, fill=INK, rx=12))
    b.append(txt(22, 328, 'SQ5  ·  48 INPUT CHANNELS', size=16, fill=WHITE, font=MONO, weight='700', ls='0.8'))
    b.append(txt(978, 329, 'Each input goes to MAIN LR, STUDIO, STAGE MIX, BAND MIX and FX sends.', size=13.8, fill=DARK_MUT, anchor='end'))

    # ---- MAIN LR card
    b.append(arrow(120, 346, 120, 362, stroke=TEAL, sw=2, head=7))
    b.append(rect(0, 366, 300, 134, fill=PAPER2, stroke=TEAL, sw=1.6, rx=14))
    b.append(txt(18, 392, 'MAIN LR  ·  STEREO', size=13, fill=TEAL, font=MONO, weight='700', ls='0.5'))
    b.append(txt(18, 426, 'House mix', size=23, fill=INK, font=DISP))
    b.append(txt(18, 452, 'Feed: every input. Master: +0.57 dB.', size=12.8, fill=MUT))
    b.append(txt(18, 474, 'Drives the room. Also feeds STREAM.', size=12.8, fill=INK))

    # ---- STUDIO card
    b.append(rect(0, 520, 300, 122, fill=PAPER2, stroke=VIOLET, sw=1.6, rx=14))
    b.append(txt(18, 546, 'STUDIO  ·  MONO AUX', size=13, fill=VIOLET, font=MONO, weight='700', ls='0.5'))
    b.append(txt(18, 580, 'Stream trim', size=23, fill=INK, font=DISP))
    b.append(txt(18, 604, 'Feed: every input. Aux fader: +0.29 dB.', size=12.8, fill=MUT))
    b.append(txt(18, 626, 'Post-fader. Mono only: no L/R width.', size=12.8, fill=INK))

    # arrows into STREAM
    b.append(arrow(300, 410, 322, 410, stroke=TEAL, sw=2, head=7))
    b.append(arrow(300, 582, 322, 582, stroke=VIOLET, sw=2, head=7))

    # ---- STREAM card
    b.append(rect(324, 366, 676, 282, fill=INK, rx=16))
    b.append(txt(350, 398, 'STREAM = MATRIX 2  ·  STEREO', size=14, fill=AMBER_L, font=MONO, weight='700', ls='0.8'))
    b.append(txt(352, 458, '−18.39', size=52, fill=WHITE, font=DISP))
    b.append(txt(574, 456, 'dB', size=24, fill=AMBER_L, font=DISP))
    b.append(txt(352, 486, 'STREAM master fader in the saved show (NVDATA)', size=13.2, fill=DARK_MUT))
    b.append(rect(348, 506, 624, 1, fill='#2D4548'))
    b.append(circle(368, 540, 6, fill=TEAL_L))
    b.append(txt(386, 546, 'from MAIN LR', size=15, fill=WHITE, font=MONO, weight='700'))
    b.append(txt(974, 546, '+0.14 dB', size=17, fill=TEAL_L, font=MONO, weight='700', anchor='end'))
    b.append(circle(368, 582, 6, fill='#A99BF2'))
    b.append(txt(386, 588, 'from STUDIO', size=15, fill=WHITE, font=MONO, weight='700'))
    b.append(txt(974, 588, '−12.26 dB', size=17, fill='#B9AEF5', font=MONO, weight='700', anchor='end'))
    b.append(txt(350, 626, 'The stream is mostly LR: Studio sits 12.4 dB lower.', size=13.2, fill=DARK_MUT))

    # MAIN LR to HOUSE path
    b.append(path('M 300 472 L 313 472 L 313 644 L 150 644', stroke=TEAL, sw=2))
    b.append(arrow(150, 646, 150, 656, stroke=TEAL, sw=2, head=7))

    # ---- HOUSE card
    b.append(rect(0, 658, 300, 144, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(18, 684, 'HOUSE  ·  FROM MAIN LR', size=13.2, fill=TEAL, font=MONO, weight='700', ls='0.5'))
    b.append(txt(18, 710, 'DX168 Out 5/6 → house speakers', size=12.8, fill=INK))
    b.append(txt(18, 732, 'AES L/R → house speakers (second path)', size=12.8, fill=INK))
    b.append(txt(18, 754, 'Local 10 → SUB (EV Q44)', size=12.8, fill=INK))
    b.append(txt(18, 784, 'Room adds its own reverb and blend.', size=12.5, fill=MUT))

    # ---- OTHER PATCHES
    b.append(rect(0, 818, 300, 142, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(18, 844, 'OTHER OUTPUT PATCHES', size=13.2, fill=MUT, font=MONO, weight='700', ls='0.5'))
    b.append(txt(18, 870, 'STAGE MIX → DX168 Out 1', size=12.8, fill=INK))
    b.append(txt(18, 892, 'BAND MIX → DX168 Out 2 + Local 3', size=12.8, fill=INK))
    b.append(txt(18, 914, 'STREAM L copy → Local Out 1', size=12.8, fill=INK))
    b.append(txt(18, 940, 'FX 1–8 → available for reverb / delay', size=12.4, fill=MUT))

    # STREAM down to A/B jack
    b.append(arrow(830, 648, 830, 664, stroke=AMBER, sw=3, head=9))
    b.append(rect(324, 668, 316, 74, fill=PAPER2, stroke=VIOLET, sw=1.2, rx=12))
    b.append(txt(342, 692, 'STUDIO OUTPUT  ·  Local 8', size=13.0, fill=VIOLET, font=MONO, weight='700'))
    b.append(txt(342, 714, 'Local 8 carries the Studio mix only.', size=12.4, fill=MUT))
    b.append(txt(342, 732, 'It also feeds STREAM through Matrix 2.', size=12.4, fill=MUT))
    b.append(rect(664, 668, 336, 74, fill=AMBER_PALE, stroke=AMBER, sw=1.4, rx=12))
    b.append(txt(682, 692, 'SQ5 A/B JACK', size=13.5, fill='#7A4E06', font=MONO, weight='700'))
    b.append(txt(682, 714, 'A = Stream L  ·  B = Stream R → ATEM Mic 1', size=12.4, fill=INK))
    b.append(txt(682, 732, 'direct cable; no mixer in between', size=12.4, fill=MUT))

    # WHY box
    b.append(rect(324, 760, 316, 114, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
    b.append(txt(342, 786, 'WHY THIS PAGE MATTERS', size=13.2, fill=INK, font=MONO, weight='700'))
    b.append(lines(342, 810, ['STREAM receives MAIN LR at +0.14 dB,', 'but STUDIO only at −12.26 dB. The stream', 'is almost the house mix. Studio is too low', 'to act as a real trim.'], size=12.4, lh=17, fill=MUT))

    # ATEM card
    b.append(arrow(830, 744, 830, 756, stroke=AMBER, sw=3, head=9))
    b.append(rect(664, 760, 336, 154, fill=INK, rx=14))
    b.append(txt(684, 788, 'ATEM MINI EXTREME  ·  MIC 1', size=13.2, fill=AMBER_L, font=MONO, weight='700', ls='0.5'))
    b.append(txt(684, 816, 'Set Mic 1 to LINE, not Mic.', size=16, fill=WHITE, font=MONO, weight='700'))
    b.append(txt(684, 840, 'Mic 1 ON  ·  every AFV button OFF', size=12.6, fill=DARK_MUT))
    b.append(txt(684, 862, 'After fader: peaks −12 to −10 dBFS.', size=12.6, fill=DARK_MUT))
    b.append(txt(684, 886, 'Turn down at SQ5. Save startup state.', size=12.6, fill=DARK_MUT))
    b.append(arrow(748, 914, 704, 930, stroke=AMBER_L, sw=2, head=7))
    b.append(arrow(900, 914, 944, 930, stroke=AMBER_L, sw=2, head=7))
    b.append(rect(664, 934, 160, 68, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
    b.append(txt(680, 958, 'YOUTUBE', size=13, fill=INK, font=MONO, weight='700'))
    b.append(txt(680, 978, 'ATEM direct stream', size=12.2, fill=MUT))
    b.append(rect(834, 934, 166, 68, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
    b.append(txt(850, 958, 'LAPTOP 1  ·  OBS', size=13, fill=INK, font=MONO, weight='700'))
    b.append(txt(850, 978, 'USB-C Out 3 → backup', size=12.2, fill=MUT))
    b.append(txt(850, 995, 'stream + headphones', size=12.2, fill=MUT))

    # truth strip
    b.append(rect(0, 1014, 1000, 82, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(20, 1040, 'READ THE NUMBERS  ·  STREAM MASTER −18.39 dB  ·  LR→STREAM +0.14 dB  ·  STUDIO→STREAM −12.26 dB', size=13.0, fill=INK, font=MONO, weight='700', ls='0.2'))
    b.append(txt(20, 1064, 'Values from the saved show NVDATA (Dec 2026). SCENE 012 stores STREAM master +0.14 dB: a recall adds 18.5 dB.', size=12.2, fill=CORAL, font=MONO, weight='700'))
    b.append(txt(20, 1086, 'FX 1–8: available. ST1–ST3 and USB tie lines go to USB record only. Talkback has its own jack.', size=12.4, fill=MUT))
    return fig(W, H, ''.join(b))


def mono_stereo():
    b = []
    # left diagrams
    b.append(rect(0, 0, 590, 182, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(20, 28, 'TRUE STEREO  ·  left and right carry different sound', size=14.5, fill=TEAL, font=MONO, weight='700', ls='0.4'))
    b.append(path(wave(24, 116, 96, 26, 1.4), stroke=TEAL, sw=3.5))
    b.append(txt(24, 146, 'L', size=13, fill=TEAL, font=MONO, weight='700'))
    b.append(path(wave(24, 116, 142, 26, 2.2), stroke=AMBER, sw=3, dash='7 5'))
    b.append(txt(24, 170, 'R', size=13, fill='#8A5A08', font=MONO, weight='700'))
    b.append(arrow(124, 120, 166, 120, stroke=TEAL, sw=2, head=7))
    b.append(rect(172, 76, 150, 86, fill=TEAL_PALE, stroke=TEAL, sw=1.4, rx=10))
    b.append(txt(247, 110, 'MAIN LR', size=15, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(247, 132, 'stereo mix', size=13, fill=MUT, anchor='middle'))
    b.append(arrow(326, 104, 366, 104, stroke=TEAL, sw=2, head=7))
    b.append(arrow(326, 138, 366, 138, stroke=AMBER, sw=2, head=7))
    b.append(rect(372, 76, 198, 86, fill=INK, rx=10))
    b.append(txt(390, 110, 'STREAM · Matrix 2', size=14, fill=WHITE, font=MONO, weight='700'))
    b.append(txt(390, 132, 'L and R stay different', size=13, fill=DARK_MUT))
    b.append(txt(372, 62, 'Width survives.', size=14, fill=TEAL, font=MONO, weight='700'))

    b.append(rect(0, 200, 590, 250, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(20, 230, 'MONO AUX INTO A STEREO MATRIX  ·  your current Studio path', size=14.5, fill=CORAL, font=MONO, weight='700', ls='0.2'))
    for i in range(3):
        yy = 270 + i * 30
        b.append(circle(42, yy, 8, fill=VIOLET))
        b.append(line(50, yy, 100, yy, stroke=VIOLET, sw=2))
    b.append(path('M 100 270 L 100 330 M 100 330 L 128 330', stroke=VIOLET, sw=2))
    b.append(rect(130, 296, 138, 68, fill=VIOLET_PALE, stroke=VIOLET, sw=1.4, rx=10))
    b.append(txt(199, 322, 'STUDIO', size=14, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(199, 342, 'mono aux', size=13, fill=MUT, anchor='middle'))
    b.append(arrow(270, 330, 306, 330, stroke=VIOLET, sw=2.2, head=8))
    b.append(rect(312, 286, 120, 88, fill=INK, rx=10))
    b.append(txt(372, 318, 'STREAM', size=14, fill=WHITE, font=MONO, weight='700', anchor='middle'))
    b.append(txt(372, 338, 'Matrix 2', size=12, fill=DARK_MUT, anchor='middle'))
    b.append(txt(372, 356, 'L = R', size=13, fill=CORAL_L, font=MONO, weight='700', anchor='middle'))
    b.append(arrow(434, 310, 470, 292, stroke=TEAL, sw=2, head=7))
    b.append(arrow(434, 350, 470, 368, stroke=AMBER, sw=2, head=7))
    b.append(txt(478, 288, 'L', size=13, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(478, 374, 'R', size=13, fill='#8A5A08', font=MONO, weight='700'))
    b.append(path(wave(478, 564, 310, 20, 1.8), stroke=TEAL, sw=3.2))
    b.append(path(wave(478, 564, 352, 20, 1.8), stroke=AMBER, sw=3, dash='6 4'))
    b.append(txt(20, 406, 'A mono bus has one signal. The stereo matrix copies it to two outputs.', size=14, fill=INK))
    b.append(txt(20, 428, 'That is DUAL MONO: two speakers, one picture. No width is created.', size=14, fill=CORAL, font=MONO, weight='700'))

    # right stats card
    b.append(rect(614, 0, 386, 450, fill=INK, rx=16))
    b.append(txt(638, 32, 'WHAT THE 27 DEC STREAM MEASURED', size=13.5, fill=AMBER_L, font=MONO, weight='700', ls='0.4'))
    b.append(txt(638, 92, '+0.997', size=46, fill=WHITE, font=DISP))
    b.append(txt(638, 118, 'median left/right correlation (0 = wide, +1 = identical)', size=13, fill=DARK_MUT))
    b.append(rect(638, 136, 338, 1, fill='#2D4548'))
    stats = [
        ('6,126 / 9,053 s', 'above +0.995 correlation'),
        ('+1.000', 'speech correlation: pure dual mono'),
        ('−28.2 dB', 'side level below mid'),
        ('0.3–1.7 dB', 'right louder than left in music'),
        ('2.07 ×', 'right channel clipped more than left'),
    ]
    for i, (big, small) in enumerate(stats):
        y = 168 + i * 55
        b.append(txt(638, y, big, size=18, fill=TEAL_L if i < 3 else CORAL_L, font=MONO, weight='700'))
        b.append(txt(638, y + 20, small, size=13.2, fill=DARK_MUT))
    return fig(1000, 452, ''.join(b))


def fx_loop():
    b = []
    b.append(rect(0, 0, 1000, 246, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(20, 30, 'SEND → EFFECT → RETURN', size=15, fill=INK, font=MONO, weight='700', ls='0.7'))
    b.append(rect(22, 82, 122, 62, fill=INK, rx=10))
    b.append(txt(83, 108, 'CHANNEL', size=13.5, fill=WHITE, font=MONO, weight='700', anchor='middle'))
    b.append(txt(83, 126, 'e.g. LEAD', size=12.5, fill=DARK_MUT, anchor='middle'))
    b.append(arrow(146, 98, 738, 98, stroke=TEAL, sw=2.4, head=8))
    b.append(txt(360, 86, 'DRY SIGNAL  ·  the voice as it is', size=13.5, fill=TEAL, font=MONO, weight='700'))
    b.append(rect(744, 72, 136, 52, fill=TEAL_PALE, stroke=TEAL, sw=1.3, rx=10))
    b.append(txt(812, 96, 'LR / MIX', size=13.5, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(812, 114, 'room hears this', size=12.5, fill=MUT, anchor='middle'))
    b.append(circle(200, 98, 5, fill=CORAL))
    b.append(path('M 200 102 L 200 176', stroke=CORAL, sw=2.4))
    b.append(txt(212, 138, 'FX SEND', size=12.5, fill=CORAL, font=MONO, weight='700'))
    b.append(arrow(200, 176, 268, 176, stroke=CORAL, sw=2.4, head=8))
    b.append(rect(274, 146, 152, 60, fill=CORAL_PALE, stroke=CORAL, sw=1.3, rx=10))
    b.append(txt(350, 171, 'FX ENGINE', size=13.5, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(350, 190, 'reverb · delay · chorus', size=12.5, fill=MUT, anchor='middle'))
    b.append(arrow(428, 176, 486, 176, stroke=CORAL, sw=2.4, head=8))
    b.append(rect(492, 146, 148, 60, fill=CORAL_PALE, stroke=CORAL, sw=1.3, rx=10))
    b.append(txt(566, 171, 'FX RETURN', size=13.5, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(566, 190, 'wet level control', size=12.5, fill=MUT, anchor='middle'))
    b.append(arrow(642, 166, 744, 108, stroke=MUT, sw=1.6, head=7, dash='5 5'))
    b.append(txt(702, 150, 'to LR (optional)', size=12.2, fill=MUT, font=MONO))
    b.append(arrow(642, 188, 744, 190, stroke=AMBER, sw=2.6, head=8))
    b.append(rect(744, 160, 236, 64, fill=INK, rx=10))
    b.append(txt(762, 184, 'STUDIO → STREAM ONLY', size=13.5, fill=AMBER_L, font=MONO, weight='700'))
    b.append(txt(762, 205, 'room stays dry · stream gains blend', size=12.5, fill=DARK_MUT))
    b.append(txt(20, 230, 'One channel can send to several FX engines. The dry signal always stays in the mix; the send only feeds the effect.', size=13.5, fill=MUT))

    b.append(rect(0, 266, 1000, 218, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(20, 296, 'WHAT REVERB DOES TO A SHORT SOUND  ·  amplitude over time', size=14.5, fill=INK, font=MONO, weight='700', ls='0.5'))
    gx0, gx1, gy, gh = 60, 950, 380, 70
    b.append(line(gx0, gy, gx1, gy, stroke=INK, sw=1.2))
    b.append(txt(950, 432, 'time  →', size=12.5, fill=MUT, font=MONO, anchor='end'))
    b.append(line(100, gy, 100, gy - 54, stroke=TEAL, sw=4))
    b.append(rect(86, gy - 76, 28, 20, fill=TEAL, rx=5))
    b.append(txt(100, gy - 82, 'DRY', size=12.5, fill=TEAL, font=MONO, weight='700', anchor='middle'))
    b.append(line(100, gy, 160, gy, stroke=LINE, sw=1, dash='3 3'))
    b.append(txt(132, 402, 'pre-delay', size=12.5, fill=MUT, font=MONO, anchor='middle'))
    pts = []
    for i in range(1, 180):
        t = i / 179
        x = 160 + t * 720
        y = gy - 46 * math.exp(-t * 4.2) * (0.86 + 0.14 * math.sin(t * 70))
        pts.append(f'{fmt(x)} {fmt(y)}')
    b.append(path('M 160 ' + str(gy) + ' L ' + ' L '.join(pts) + f' L {160 + 720} {gy} Z', fill=AMBER, stroke='none', opacity=0.18))
    b.append(path('M ' + ' L '.join(pts), stroke=AMBER, sw=3))
    b.append(line(160, gy, 160, gy - 46, stroke=AMBER, sw=3.5))
    b.append(txt(172, 322, 'WET  ·  reflections build a tail after the sound', size=13.5, fill='#8A5A08', font=MONO, weight='700'))
    b.append(line(160 + 720 * 0.66, gy, 160 + 720 * 0.66, gy - 58, stroke=CORAL, sw=1.3, dash='4 4'))
    b.append(txt(160 + 720 * 0.66 + 8, gy - 52, 'decay time (RT60)', size=12.5, fill=CORAL, font=MONO, weight='700'))
    b.append(txt(950, 400, 'too long = wash and mud · too short = dry and separated', size=13, fill=MUT, anchor='end'))
    return fig(1000, 484, ''.join(b))


def two_audiences():
    b = []
    # left room
    b.append(rect(0, 0, 486, 422, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(rect(0, 0, 486, 7, fill=AMBER, rx=3))
    b.append(txt(24, 36, 'IN THE ROOM', size=16, fill='#8A5A08', font=MONO, weight='700', ls='1'))
    b.append(txt(24, 66, 'You hear the speakers + the room + the people.', size=15, fill=INK))
    steps = [('1', 'Sources and microphones', 'voices, drums, keys, bass'), ('2', 'SQ5 house mix (MAIN LR)', 'mixed, panned, amplified'), ('3', 'Speakers and subwoofer', 'sound fills the air'), ('4', 'Room + congregation', 'reflections, bodies, singing')]
    for i, (n, title, sub) in enumerate(steps):
        y = 90 + i * 64
        b.append(circle(40, y + 20, 15, fill=AMBER))
        b.append(txt(40, y + 25, n, size=13, fill=INK, font=MONO, weight='700', anchor='middle'))
        b.append(rect(66, y, 396, 46, fill='#FFFFFF', stroke=LINE, sw=1, rx=10, opacity=0.7))
        b.append(txt(82, y + 20, title, size=14.5, fill=INK, font=MONO, weight='700'))
        b.append(txt(82, y + 37, sub, size=13, fill=MUT))
        if i < 3:
            b.append(arrow(40, y + 38, 40, y + 60, stroke=AMBER, sw=1.8, head=5))
    b.append(txt(24, 370, 'The room adds natural reverb and blend.', size=15, fill='#8A5A08', font=MONO, weight='700'))
    b.append(txt(24, 394, 'It hides small imbalances. It also hides the clipping.', size=14, fill=MUT))

    # right stream
    b.append(rect(514, 0, 486, 422, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(rect(514, 0, 486, 7, fill=TEAL, rx=3))
    b.append(txt(538, 36, 'ON THE STREAM', size=16, fill=TEAL, font=MONO, weight='700', ls='1'))
    b.append(txt(538, 66, 'The viewer hears only the mix you send.', size=15, fill=INK))
    steps = [('1', 'Selected bus (mostly MAIN LR)', 'no room reflections, no audience', CORAL), ('2', 'STREAM matrix → ATEM Mic 1', 'gain, cable, Line/Mic setting', CORAL), ('3', 'ATEM encoder → platform', 'compressed stereo audio', AMBER), ('4', 'Phone speaker or headphones', 'small speakers lose bass', TEAL)]
    for i, (n, title, sub, col) in enumerate(steps):
        y = 90 + i * 64
        b.append(circle(554, y + 20, 15, fill=col))
        b.append(txt(554, y + 25, n, size=13, fill=WHITE if col != AMBER else INK, font=MONO, weight='700', anchor='middle'))
        b.append(rect(580, y, 396, 46, fill='#FFFFFF', stroke=LINE, sw=1, rx=10, opacity=0.7))
        b.append(txt(596, y + 20, title, size=14.5, fill=INK, font=MONO, weight='700'))
        b.append(txt(596, y + 37, sub, size=13, fill=MUT))
        if i < 3:
            b.append(arrow(554, y + 38, 554, y + 60, stroke=TEAL, sw=1.8, head=5))
    b.append(txt(538, 370, 'No room sound. No visual cue. No second chance.', size=15, fill=TEAL, font=MONO, weight='700'))
    b.append(txt(538, 394, 'Every gap, jump and clipped peak is easy to hear.', size=14, fill=MUT))
    # centre divider marker
    b.append(circle(500, 184, 18, fill=INK))
    b.append(txt(500, 189, 'vs', size=13, fill=WHITE, font=MONO, weight='700', anchor='middle'))
    return fig(1000, 424, ''.join(b))


def stream_timeline():
    W, H = 1000, 566
    b = []
    x0, x1, y0, y1 = 78, 964, 62, 410
    tmax = 151.0
    lmax, lmin = 0.0, -38.0
    def tx(t): return x0 + t / tmax * (x1 - x0)
    def ty(l): return y0 + (lmax - l) / (lmax - lmin) * (y1 - y0)
    b.append(rect(x0, y0, x1 - x0, y1 - y0, fill=PAPER2, stroke=LINE, sw=1.2, rx=10))
    b.append(rect(x0, ty(-6), x1 - x0, ty(-12) - ty(-6), fill='#F7E3DC', opacity=0.65))
    b.append(txt(x1 - 10, ty(-6) + 18, 'TOO HOT  ·  clipping risk', size=13, fill=CORAL, font=MONO, weight='700', anchor='end'))
    for v in (0, -6, -12, -18, -24, -30, -36):
        yy = ty(v)
        b.append(line(x0, yy, x1, yy, stroke=INK if v == 0 else LINE, sw=1.3 if v == 0 else 1, dash=None if v == 0 else '3 5'))
        b.append(txt(x0 - 10, yy + 5, str(v), size=14, fill=MUT, font=MONO, anchor='end'))
    b.append(txt(18, 36, 'LOUDNESS  ·  LUFS', size=13.2, fill=MUT, font=MONO, weight='700'))
    b.append(txt(190, 36, 'CLIPPING 13 MIN (39:22–52:31) · TP +3.2 dBFS · 3.12% samples at ceiling', size=12.8, fill=CORAL, font=MONO, weight='700'))
    yy = ty(-14)
    b.append(line(x0, yy, x1, yy, stroke=TEAL, sw=1.6, dash='6 5'))
    b.append(txt(x0 + 10, yy - 8, 'online target ≈ −14 LUFS', size=13.5, fill=TEAL, font=MONO, weight='700'))
    for t in range(0, 151, 15):
        xx = tx(t)
        b.append(line(xx, y1, xx, y1 + 5, stroke=MUT, sw=1.2))
        b.append(txt(xx, y1 + 24, f'{t}', size=13.5, fill=MUT, font=MONO, anchor='middle'))
    b.append(txt(x1, y1 + 44, 'minutes into the 27 Dec stream  (total 150:53)', size=13.5, fill=MUT, font=MONO, anchor='end'))
    sections = [
        (0, 29.5, -23.3, 'PRE-SERVICE', TEAL),
        (30, 39.5, -23.3, 'TALK', TEAL),
        (39.6, 52.6, -3.5, 'LOUD', CORAL),
        (57, 90, -18.2, 'WORSHIP', AMBER),
        (92, 123, -32.7, 'SERMON', MUT),
        (124, 132.5, -20.9, 'MEDLEY', AMBER),
        (133, 150.7, -35.8, 'CLOSE', MUT),
    ]
    base = y1 - 6
    for a, c, l, name, col in sections:
        xa, xc, yt = tx(a), tx(c), ty(l)
        b.append(rect(xa + 2, yt, xc - xa - 4, base - yt, fill=col, rx=6, opacity=0.86 if col != MUT else 0.5))
        cx = (xa + xc) / 2
        if name == 'LOUD':
            b.append(txt(cx, yt + 22, f'{l:.1f}', size=15, fill=WHITE, font=MONO, weight='700', anchor='middle'))
            b.append(txt(cx, base - 10, name, size=11.4, fill=WHITE, font=MONO, weight='700', anchor='middle'))
        elif name == 'CLOSE':
            b.append(txt(cx, yt - 24, f'{l:.1f}', size=15, fill=INK, font=MONO, weight='700', anchor='middle'))
            b.append(txt(cx, yt - 6, name, size=11.2, fill=MUT, font=MONO, weight='700', anchor='middle'))
        else:
            b.append(txt(cx, yt - 10, f'{l:.1f}', size=16, fill=INK, font=MONO, weight='700', anchor='middle'))
            b.append(txt(cx, base - 10, name, size=11.2, fill=WHITE if col in (CORAL, TEAL, AMBER) else INK, font=MONO, weight='700', anchor='middle'))
    b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="6 4" rx="8"/>' % (tx(39.6) + 1, ty(-3.5) - 2, tx(52.6) - tx(39.6) - 2, base - ty(-3.5) + 2, CORAL))
    b.append(txt(x0, 524, 'Bar height = average loudness of each measured part. Gaps are parts with no speech or music measured here, not silence.', size=13.2, fill=MUT))
    return fig(W, H, ''.join(b))


def meter_bridge():
    b = []
    # peak meter card
    b.append(rect(0, 0, 468, 470, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 30, 'PEAK METER  ·  dBFS', size=15, fill=INK, font=MONO, weight='700', ls='0.6'))
    b.append(txt(22, 52, 'Shows the tallest sample. One spike can clip.', size=13.8, fill=MUT))
    mx, my0, my1 = 72, 84, 386
    def py(v): return my0 + (0 - v) / 60 * (my1 - my0)
    zones = [(0, -10, '#EBB5A8'), (-10, -18, '#F1D6A6'), (-18, -60, '#C9DFD5')]
    for hi, lo, fill in zones:
        b.append(rect(mx, py(hi), 42, py(lo) - py(hi), fill=fill))
    b.append(rect(mx, my0, 42, my1 - my0, fill='none', stroke=INK, sw=1.4))
    for v in (0, -6, -10, -18, -24, -36, -48, -60):
        b.append(line(mx + 44, py(v), mx + 54, py(v), stroke=INK if v in (0, -10) else MUT, sw=1.4))
        b.append(txt(mx + 60, py(v) + 5, str(v), size=13.5, fill=INK if v in (0, -10) else MUT, font=MONO, weight='700' if v in (0, -10) else '400'))
    b.append(rect(mx + 5, py(-24), 32, py(-60) - py(-24), fill=TEAL, opacity=0.72, rx=2))
    b.append(rect(mx + 5, py(-10), 32, py(-12) - py(-10) + 1, fill=TEAL, opacity=0.92, rx=2))
    tx_ = 196
    b.append(txt(tx_, py(0) + 5, '0 dBFS = hard wall', size=12.8, fill=INK, font=MONO, weight='700'))
    b.append(txt(tx_, py(-10) + 5, 'red above −10 dBFS · aim −12 to −10', size=12.4, fill='#8A5A08', font=MONO, weight='700'))
    b.append(txt(tx_, py(-30), 'normal level lives here', size=12.8, fill=MUT))
    b.append(txt(22, 424, '27 Dec true peak: +3.4 dBFS.', size=14, fill=CORAL, font=MONO, weight='700'))
    b.append(txt(22, 446, 'Reconstructed peaks crossed 0 dBFS.', size=12.8, fill=MUT))

    # loudness card
    b.append(rect(500, 0, 500, 470, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(522, 30, 'LOUDNESS  ·  LUFS', size=15, fill=INK, font=MONO, weight='700', ls='0.6'))
    b.append(txt(978, 30, 'online target ≈ −14 LUFS', size=12.2, fill=TEAL, font=MONO, weight='700', anchor='end'))
    b.append(txt(522, 52, 'Shows how loud the whole programme feels over time.', size=13.8, fill=MUT))
    lx0, lx1, ly = 548, 972, 88
    lmin, lmax = -40, 0
    def lx(v): return lx0 + (v - lmin) / (lmax - lmin) * (lx1 - lx0)
    b.append(rect(lx(-16), ly - 16, lx(-12) - lx(-16), 32, fill=TEAL_PALE, stroke=TEAL, sw=1.2, rx=4))
    b.append(txt((lx(-16) + lx(-12)) / 2, ly + 4, 'TARGET', size=10.2, fill=TEAL, font=MONO, weight='700', anchor='middle'))
    for v in (-40, -30, -24, -18, -14, -10, -4, 0):
        b.append(line(lx(v), ly + 16, lx(v), ly + 23, stroke=MUT, sw=1.2))
        b.append(txt(lx(v), ly + 40, str(v), size=12.8, fill=MUT, font=MONO, anchor='middle'))
    bars = [('27 Dec overall', -9.8, CORAL, 146, '−9.8 LUFS  ·  too hot', 'in'), ('39:35–52:35 block', -3.5, CORAL, 194, '−3.5 LUFS  ·  severe', 'in'), ('quiet close 133–150', -35.8, MUT, 242, '−35.8 LUFS  ·  far too quiet', 'out')]
    for label, val, col, y, note, pos in bars:
        b.append(txt(522, y, label, size=13.2, fill=MUT, font=MONO, weight='700'))
        b.append(rect(lx0, y + 10, lx(val) - lx0, 17, fill=col, rx=6, opacity=0.85 if col != MUT else 0.5))
        if pos == 'in':
            b.append(txt(lx0 + 7, y + 23, note, size=12.2, fill=WHITE, font=MONO, weight='700'))
        else:
            b.append(txt(lx(val) + 10, y + 23, note, size=12.2, fill=INK, font=MONO, weight='700'))
    b.append(txt(522, 300, 'Loudness range (LRA): 27.4 LU', size=17, fill=INK, font=MONO, weight='700'))
    b.append(txt(522, 324, 'The service swung from −35.8 LUFS to −3.5 LUFS.', size=13.8, fill=MUT))
    b.append(txt(522, 346, 'A viewer should not need to touch the volume knob.', size=13.8, fill=MUT))
    b.append(rect(522, 364, 456, 68, fill=INK, rx=10))
    b.append(txt(540, 390, 'Peak meter protects the equipment.', size=14, fill=AMBER_L, font=MONO, weight='700'))
    b.append(txt(540, 414, 'Loudness meter protects the listener.', size=14, fill=TEAL_L, font=MONO, weight='700'))
    return fig(1000, 470, ''.join(b))


def atem_levels():
    b = []
    boxes = [
        (0, 'SQ5 A/B JACK', ['STREAM L/R output', 'pro line: +4 dBu nominal', 'max output +22 dBu'], TEAL, TEAL_PALE),
        (258, 'ATEM MIC 1', ['3.5 mm unbalanced stereo', 'SET TO LINE, NOT MIC', 'max input +6 dBV'], CORAL, CORAL_PALE),
        (516, 'ATEM GAIN + FADER', ['gain above −5 = analogue', 'below −5 = digital trim', 'meter sits AFTER the fader'], AMBER, AMBER_PALE),
        (774, 'DIGITAL STREAM', ['0 dBFS = hard wall', 'USB-C → OBS / YouTube', 'never let peaks reach 0'], VIOLET, VIOLET_PALE),
    ]
    for x, title, rows, col, pale in boxes:
        b.append(rect(x, 14, 226, 166, fill=pale, stroke=col, sw=1.5, rx=14))
        b.append(txt(x + 18, 46, title, size=14, fill=col if col != AMBER else '#7A4E06', font=MONO, weight='700', ls='0.4'))
        b.append(lines(x + 18, 78, rows, size=13.8, lh=25, fill=INK, weight='500'))
        if x < 700:
            b.append(arrow(x + 228, 96, x + 254, 96, stroke=INK, sw=2.2, head=8))
    # pad pill and note
    b.append(path('M 240 180 L 240 214 L 180 214', stroke=CORAL, sw=1.6, dash='4 4'))
    b.append(rect(28, 202, 152, 34, fill=PAPER2, stroke=CORAL, sw=1.2, rx=17))
    b.append(txt(104, 224, '10–20 dB pad?', size=13.2, fill=CORAL, font=MONO, weight='700', anchor='middle'))
    b.append(txt(28, 256, 'Only if still distorted after Line + lower SQ5 level.', size=12.4, fill=MUT))
    b.append(txt(536, 202, 'Turning down the ATEM fader can hide', size=13.2, fill=CORAL, font=MONO, weight='700'))
    b.append(txt(536, 220, 'input clipping from its meter.', size=13.2, fill=CORAL, font=MONO, weight='700'))
    b.append(txt(536, 242, 'Set the level at the SQ5 STREAM master, not only at the ATEM.', size=12.5, fill=INK))

    # waveform cards
    b.append(rect(0, 268, 486, 258, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 298, 'CLEAN  ·  round peaks', size=15, fill=TEAL, font=MONO, weight='700', ls='0.5'))
    b.append(txt(22, 320, 'The waveform stays inside the digital limit.', size=14, fill=MUT))
    cx, cy = 243, 420
    b.append(rect(40, 348, 406, 144, fill='#FFFFFF', stroke=LINE, sw=1, rx=8, opacity=0.6))
    for yy in (cy - 58, cy, cy + 58):
        b.append(line(48, yy, 438, yy, stroke=LINE, sw=1, dash='3 5'))
    b.append(path(wave(56, 430, cy, 52, 2.2), stroke=TEAL, sw=3.5))
    for i in range(1, 20):
        xx = 56 + i * (374 / 20)
        yy = cy - 52 * math.sin(2 * math.pi * 2.2 * (i / 20))
        b.append(circle(xx, yy, 3.4, fill=TEAL))
    b.append(txt(22, 512, 'Round top, headroom left, no distortion.', size=13.5, fill=TEAL, font=MONO, weight='700'))

    b.append(rect(514, 268, 486, 258, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(536, 298, 'CLIPPED  ·  flat tops', size=15, fill=CORAL, font=MONO, weight='700', ls='0.5'))
    b.append(txt(536, 320, 'Peaks hit 0 dBFS and are cut flat. Shape is lost.', size=14, fill=MUT))
    d = []
    n = 220
    for i in range(n + 1):
        t = i / n
        xx = 570 + t * 374
        yy = cy - 82 * math.sin(2 * math.pi * 2.2 * t)
        clip = 50
        yy = max(cy - clip, min(cy + clip, yy))
        d.append(f'{fmt(xx)} {fmt(yy)}')
    b.append(rect(552, 348, 406, 144, fill='#FFFFFF', stroke=LINE, sw=1, rx=8, opacity=0.6))
    for yy in (cy - 58, cy, cy + 58):
        b.append(line(560, yy, 950, yy, stroke=LINE, sw=1, dash='3 5'))
    b.append(line(560, cy - 50, 950, cy - 50, stroke=CORAL, sw=1.2, dash='4 4'))
    b.append(line(560, cy + 50, 950, cy + 50, stroke=CORAL, sw=1.2, dash='4 4'))
    b.append(path('M ' + ' L '.join(d), stroke=CORAL, sw=3.5))
    for i in range(1, 20):
        tt = i / 20
        xx = 570 + tt * 374
        yy = cy - 82 * math.sin(2 * math.pi * 2.2 * tt)
        clipped = abs(yy - cy) > 50
        yy = max(cy - clip, min(cy + clip, yy))
        b.append(circle(xx, yy, 3.4, fill=CORAL if clipped else TEAL))
    b.append(line(756, cy - 80, 756, cy - 50, stroke=INK, sw=1.2, dash='3 3'))
    b.append(txt(766, cy - 82, 'original peak (lost)', size=12.5, fill=MUT, font=MONO))
    b.append(txt(536, 512, 'A flat top adds harsh harmonics. It cannot be undone.', size=13.5, fill=CORAL, font=MONO, weight='700'))
    return fig(1000, 530, ''.join(b))


def scene_gain_trap():
    b = []
    b.append(txt(0, 26, 'STREAM MASTER FADER  ·  WHAT A SCENE RECALL DOES', size=15, fill=INK, font=MONO, weight='700', ls='0.6'))
    x0, x1 = 70, 950
    vmin, vmax = -24, 4
    def vx(v): return x0 + (v - vmin) / (vmax - vmin) * (x1 - x0)
    rows = [
        ('NVDATA  ·  saved desk now', -18.39, TEAL, 'safe starting point'),
        ('SCENE 016 / 017', -9.70, AMBER, '8.7 dB hotter'),
        ('SCENE 012', 0.14, CORAL, '18.5 dB hotter than NVDATA'),
    ]
    for i, (label, val, col, note) in enumerate(rows):
        y = 66 + i * 88
        b.append(txt(0, y - 8, label, size=14.5, fill=INK, font=MONO, weight='700'))
        b.append(rect(x0, y, x1 - x0, 42, fill='#E2E8E2', rx=8, opacity=0.8))
        bx = min(vx(0), vx(val)); bw = abs(vx(val) - vx(0))
        b.append(rect(bx, y + 3, bw, 36, fill=col, rx=7))
        b.append(rect(vx(0) - 1.5, y - 4, 3, 50, fill=INK))
        b.append(txt(vx(0), y - 9, '0 dB', size=12.5, fill=INK, font=MONO, weight='700', anchor='middle'))
        sval = f'{val:+.2f}'.replace('-', '−') + ' dB'
        b.append(txt(bx + 12 if val < 0 else bx + bw + 10, y + 28, sval, size=17, fill=WHITE if val < 0 else INK, font=MONO, weight='700'))
        b.append(txt(0, y + 60, note, size=13, fill=col, font=MONO, weight='700'))
    for v in (-24, -18, -12, -6, 0, 4):
        xx = vx(v)
        b.append(line(xx, 326, xx, 334, stroke=MUT, sw=1.2))
        b.append(txt(xx, 354, f'{v:+d}' if v > 0 else str(v).replace('-', '−'), size=13.5, fill=MUT, font=MONO, anchor='middle'))
    b.append(txt(0, 380, 'Recall SCENE 012 during a loud song: STREAM output jumps 18.5 dB in one step.', size=13.8, fill=CORAL, font=MONO, weight='700'))
    b.append(txt(0, 400, 'That is enough to overload the ATEM input.', size=13.8, fill=CORAL, font=MONO, weight='700'))
    return fig(1000, 412, ''.join(b))


def room_mics():
    b = []
    b.append(rect(0, 0, 630, 560, fill=PAPER2, stroke=LINE, sw=1.2, rx=14))
    b.append(txt(22, 30, 'FLOOR PLAN  ·  WHERE THE ROOM MICS GO', size=14.5, fill=INK, font=MONO, weight='700', ls='0.5'))
    # stage
    b.append(rect(22, 46, 586, 86, fill=INK, rx=14))
    b.append(txt(315, 74, 'STAGE', size=16, fill=WHITE, font=DISP, anchor='middle', ls='2'))
    b.append(txt(315, 92, 'band · singers · drums · pulpit', size=12.5, fill=DARK_MUT, anchor='middle'))
    for i in range(4):
        b.append(circle(120 + i * 130, 114, 8, fill=TEAL_L, opacity=0.8))
    b.append(line(22, 142, 608, 142, stroke=INK, sw=2))
    # PA speakers
    for sx in (74, 556):
        b.append(rect(sx - 28, 152, 56, 32, fill=AMBER, rx=8))
        b.append(txt(sx, 174, 'PA', size=13, fill=INK, font=MONO, weight='700', anchor='middle'))
        b.append(path(f'M {sx} 188 L {sx - 68} 336 M {sx} 188 L {sx + 68} 336', stroke=AMBER, sw=1.3, dash='4 4', opacity=0.55))
    # audience dots
    for r in range(6):
        for c in range(10):
            cx = 66 + c * 56 + (r % 2) * 14
            cy = 254 + r * 42
            b.append(circle(cx, cy, 6.5, fill=TEAL, opacity=0.30))
    # room mics
    for mx, lab, port in ((100, 'ROOM MIC A', 'ch 21 · Local 9'), (520, 'ROOM MIC B', 'ch 22 · Local 10')):
        b.append(path(f'M {mx - 8} 260 L {mx - 42} 386 L {mx + 46} 386 L {mx + 8} 260 Z', fill=CORAL, opacity=0.15))
        b.append(line(mx - 8, 260, mx - 42, 386, stroke=CORAL, sw=1.4, dash='4 4'))
        b.append(line(mx + 8, 260, mx + 46, 386, stroke=CORAL, sw=1.4, dash='4 4'))
        b.append(rect(mx - 72, 194, 144, 38, fill=WHITE, stroke=CORAL, sw=1.2, rx=8, opacity=0.96))
        b.append(txt(mx, 210, lab, size=12, fill=CORAL, font=MONO, weight='700', anchor='middle'))
        b.append(txt(mx, 225, port, size=11.5, fill=MUT, font=MONO, anchor='middle'))
        b.append(circle(mx, 250, 14, fill=CORAL))
        b.append(circle(mx, 250, 6, fill=WHITE))
    b.append(txt(315, 522, 'Aim each mic at the people, away from the PA speakers.', size=14.5, fill=INK, font=MONO, weight='700', anchor='middle'))
    b.append(txt(315, 544, 'Two mics on opposite sides cover the congregation more evenly.', size=13.5, fill=MUT, anchor='middle'))

    # right routing card
    b.append(rect(656, 0, 344, 560, fill=INK, rx=16))
    b.append(txt(678, 32, 'STREAM-ONLY SETUP', size=14, fill=AMBER_L, font=MONO, weight='700', ls='0.6'))
    steps = [
        ('1', 'PATCH', 'Local 9 → ch 21\nLocal 10 → ch 22\n(or DX168 In 12/13)', TEAL_L),
        ('2', 'TUNE', 'HPF around 100–150 Hz\nGain for healthy peaks\nMute the channel from LR', TEAL_L),
        ('3', 'SEND', 'Studio aux only\n(not MAIN LR)\nStart low, then bring up', AMBER_L),
        ('4', 'LISTEN', 'On headphones, compare\nstream with / without.\nStop when it sounds glued', AMBER_L),
    ]
    for i, (n, title, rows, col) in enumerate(steps):
        y = 58 + i * 103
        b.append(circle(694, y + 16, 15, fill=col))
        b.append(txt(694, y + 21, n, size=13, fill=INK, font=MONO, weight='700', anchor='middle'))
        b.append(txt(720, y + 12, title, size=15, fill=WHITE, font=MONO, weight='700', ls='0.5'))
        b.append(lines(678, y + 38, rows.split('\n'), size=13.5, lh=20, fill=DARK_MUT))
        if i < 3:
            b.append(line(678, y + 90, 978, y + 90, stroke='#2D4548', sw=1))
    b.append(rect(678, 478, 300, 62, fill='#1B3135', stroke=TEAL_L, sw=1, rx=10))
    b.append(txt(692, 502, 'WHY IT WORKS', size=12.5, fill=TEAL_L, font=MONO, weight='700'))
    b.append(txt(692, 524, 'Room sound glues dry channels together.', size=13.5, fill=WHITE))
    return fig(1000, 560, ''.join(b))


def desk_overview():
    b = []
    inputs = [
        (40, 'WIRELESS  ·  LOCAL 1–8', ['Ch 1–4  HH1 · LEAD · ANN MC · PASTOR', 'Ch 17–20  W1 · W2 · W3 · W4'], TEAL),
        (132, 'STAGE BOX  ·  DX168', ['SLink 1–11  →  Ch 5–15', 'Drums · bass · keys · BVs · congas'], AMBER),
        (224, 'DESK  ·  LOCAL 16', ['Ch 16  LAPTOP', 'ST1–ST3 and USB: spare / playback'], VIOLET),
    ]
    for y, title, rows, col in inputs:
        b.append(rect(0, y, 252, 80, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
        b.append(rect(0, y, 7, 80, fill=col, rx=3))
        b.append(txt(18, y + 24, title, size=13.4, fill=col if col != AMBER else '#8A5A08', font=MONO, weight='700', ls='0.4'))
        b.append(lines(16, y + 46, rows, size=12.0, lh=19, fill=INK))
        b.append(arrow(256, y + 40, 296, y + 40, stroke=col, sw=2, head=8))
    b.append(rect(0, 320, 252, 62, fill='none', stroke=LINE, sw=1.2, rx=12, dash='5 5'))
    b.append(txt(18, 344, 'SPARE', size=13.4, fill=MUT, font=MONO, weight='700', ls='0.8'))
    b.append(txt(16, 365, 'Ch 21–40: no input patched', size=12.4, fill=MUT))
    b.append(arrow(256, 351, 296, 351, stroke=LINE, sw=2, dash='5 5', head=8))

    # SQ5 panel
    b.append(rect(300, 14, 372, 536, fill=INK, rx=22))
    b.append(txt(324, 46, 'ALLEN & HEATH SQ5', size=18, fill=WHITE, font=DISP, ls='0.5'))
    b.append(txt(324, 68, '96 kHz  ·  48 input channels', size=12.2, fill=DARK_MUT, font=MONO))
    b.append(txt(324, 98, 'EVERY INPUT CHANNEL', size=12.4, fill=TEAL_L, font=MONO, weight='700', ls='1'))
    stages = ['PREAMP', 'HPF', 'GATE', 'PEQ', 'COMP', 'FADER', 'SENDS']
    sx = 322
    for i, s in enumerate(stages):
        w = 40
        b.append(rect(sx, 108, w, 52, fill='#1E3438', stroke=TEAL_L if i in (0, 5, 6) else '#355055', sw=1.2, rx=7))
        b.append(txt(sx + w / 2, 138, s, size=9.4, fill=WHITE, font=MONO, weight='700', anchor='middle'))
        if i < len(stages) - 1:
            b.append(arrow(sx + w + 1, 134, sx + w + 8, 134, stroke=TEAL_L, sw=1.3, head=5))
        sx += 49
    b.append(txt(324, 178, 'Gain → filter → dynamics → tone → level', size=11.8, fill=DARK_MUT, font=MONO))
    b.append(arrow(486, 188, 486, 208, stroke=AMBER_L, sw=2.2, head=8))
    b.append(txt(324, 226, 'BUSES  ·  WHERE THE SIGNAL GOES NEXT', size=12.6, fill=AMBER_L, font=MONO, weight='700', ls='0.8'))
    buses = [
        (238, 'MAIN LR', 'stereo house mix', TEAL_L),
        (300, 'MIXES 1–12', 'aux (mono/stereo) or group', '#B6A9F5'),
        (372, 'MATRICES 1–3', 'made from LR and mixes', AMBER_L),
        (444, 'FX 1–8', 'send → effect → return to a mix', CORAL_L),
    ]
    for y, name, desc, col in buses:
        b.append(rect(322, y, 328, 48, fill='#182D31', stroke=col, sw=1.2, rx=10))
        b.append(circle(344, y + 24, 6, fill=col))
        b.append(txt(364, y + 21, name, size=14, fill=WHITE, font=MONO, weight='700'))
        b.append(txt(364, y + 38, desc, size=12.4, fill=DARK_MUT))
    b.append(txt(486, 530, 'One source can take several roads at once.', size=12.6, fill=DARK_MUT, font=MONO, anchor='middle'))

    # outputs
    b.append(txt(700, 222, 'OUTPUTS  ·  WHERE EACH BUS LANDS', size=11.2, fill=MUT, font=MONO, weight='700', ls='0.6'))
    outs = [
        (232, 64, 'HOUSE  ·  MAIN LR', ['DX168 Out 5/6 + AES L/R → PA', 'Local 10 → SUB (EV Q44)'], TEAL),
        (296, 64, 'STAGE + BAND  ·  MIXES', ['DX168 Out 1 → stage monitors', 'Out 2 + Local 3 → band speakers'], AMBER),
        (366, 88, 'STREAM  ·  MATRIX 2', ['A/B jack → ATEM Mic 1 → YouTube', 'Laptop 1 (OBS): backup + check', 'Studio mono aux → STREAM (trim)'], AMBER),
        (462, 64, 'STUDIO  ·  MONO AUX', ['Local 8 → Studio output', 'Feeds the STREAM matrix only'], VIOLET),
    ]
    for y, h, title, rows, col in outs:
        b.append(rect(692, y, 308, h, fill=PAPER2, stroke=LINE, sw=1.2, rx=12))
        b.append(rect(692, y, 7, h, fill=col, rx=3))
        b.append(txt(712, y + 22, title, size=13.2, fill='#8A5A08' if col == AMBER else INK, font=MONO, weight='700', ls='0.4'))
        b.append(lines(712, y + 41, rows, size=12.8, lh=16.5, fill=INK if col != VIOLET else MUT))
    return fig(1000, 560, ''.join(b))


FIGS_B = {
    'desk_overview': desk_overview,
    'bus_family': bus_family,
    'aux_group_matrix': aux_group_matrix,
    'church_routing': church_routing,
    'mono_stereo': mono_stereo,
    'fx_loop': fx_loop,
    'two_audiences': two_audiences,
    'stream_timeline': stream_timeline,
    'meter_bridge': meter_bridge,
    'atem_levels': atem_levels,
    'scene_gain_trap': scene_gain_trap,
    'room_mics': room_mics,
}
