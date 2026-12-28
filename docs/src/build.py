#!/usr/bin/env python3
"""Assemble the self-contained SQ5 guide HTML from parts, SVG figures and screenshots."""
import base64
import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent
OUT = SRC.parent / 'sq5-audio-guide.html'
IMG = SRC / 'img'

from figs_a import (cover_art, sound_basics, db_ladder, freq_map, eq_anatomy,
                    compressor_fig, gate_fig, fader_dca)
from figs_b import church_routing, stream_timeline
from figs_openers import opener_1, opener_2, opener_3, opener_4, opener_5
from figs_c import (signal_path, phase_width, digital_audio, hpf_concept, bus_family,
                    pre_post, fx_flow, mix_stage, width_layers, dyn_in_mix,
                    meters_concept, room_vs_stream, room_acoustics, speakers_feedback,
                    stream_chain, loudness_targets, opener_mix)

FIGURES = {
    'cover_art': cover_art, 'sound_basics': sound_basics, 'db_ladder': db_ladder,
    'freq_map': freq_map, 'eq_anatomy': eq_anatomy, 'compressor': compressor_fig,
    'gate': gate_fig, 'fader_dca': fader_dca,
    'church_routing': church_routing, 'stream_timeline': stream_timeline,
    'opener_1': opener_1, 'opener_2': opener_2, 'opener_3': opener_3,
    'opener_4': opener_4, 'opener_5': opener_5,
    'signal_path': signal_path, 'phase_width': phase_width, 'digital_audio': digital_audio,
    'hpf_concept': hpf_concept, 'bus_family': bus_family, 'pre_post': pre_post,
    'fx_flow': fx_flow, 'mix_stage': mix_stage, 'width_layers': width_layers,
    'dyn_in_mix': dyn_in_mix, 'meters_concept': meters_concept,
    'room_vs_stream': room_vs_stream, 'room_acoustics': room_acoustics,
    'speakers_feedback': speakers_feedback, 'stream_chain': stream_chain,
    'loudness_targets': loudness_targets, 'opener_mix': opener_mix,
}

PARTS = [
    'part0_front.html',
    'part1_sound.html',
    'part2_channel.html',
    'part3_buses.html',
    'part4_mix.html',
    'part5_stream.html',
    'part6_desk.html',
    'part7_tail.html',
]

_img_cache = {}


def data_uri(name):
    if name not in _img_cache:
        p = IMG / name
        if not p.exists():
            raise SystemExit(f'unknown image: {name}')
        mime = 'image/png' if p.suffix.lower() == '.png' else 'image/jpeg'
        _img_cache[name] = f'data:{mime};base64,' + base64.b64encode(p.read_bytes()).decode('ascii')
    return _img_cache[name]


def main():
    css = (SRC / 'style.css').read_text(encoding='utf-8')
    css += '\n' + (SRC / 'style_extra.css').read_text(encoding='utf-8')
    body = []
    for name in PARTS:
        p = SRC / name
        if not p.exists():
            print(f'warning: missing {name}', file=sys.stderr)
            continue
        body.append(p.read_text(encoding='utf-8'))
    html = '\n'.join(body)

    def fig_sub(m):
        key = m.group(1)
        if key not in FIGURES:
            raise SystemExit(f'unknown figure: {key}')
        return FIGURES[key]()
    html = re.sub(r'\{\{FIG:([a-z0-9_]+)\}\}', fig_sub, html)
    html = re.sub(r'\{\{IMG:([A-Za-z0-9_.-]+)\}\}', lambda m: data_uri(m.group(1)), html)

    page_starts = [m.start() for m in re.finditer(r'<section class="page\b', html)]

    def page_no(pos):
        n = 0
        for s in page_starts:
            if s <= pos:
                n += 1
            else:
                break
        return str(n)
    out, last = [], 0
    for m in re.finditer(r'\{\{P\}\}', html):
        out.append(html[last:m.start()])
        out.append(page_no(m.start()))
        last = m.end()
    out.append(html[last:])
    html = ''.join(out)
    assert '{{' not in html, 'unreplaced placeholder remains'

    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Signal &amp; The Room — An SQ5 Audio Guide</title>
<meta name="author" content="Prepared for Samuel · KICC The Fountain of Grace">
<meta name="description" content="Audio concepts for the SQ5, beginner to advanced, with real SQ5 screens.">
<style>
{css}
</style>
</head>
<body>
{html}
</body>
</html>
'''
    OUT.write_text(doc, encoding='utf-8')
    print(f'wrote {OUT} ({len(doc)//1024} KB), pages: {len(page_starts)}')


if __name__ == '__main__':
    main()
