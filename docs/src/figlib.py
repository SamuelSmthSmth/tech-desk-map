"""Small SVG helpers for the SQ5 field guide figures."""
import html
import math

INK = '#111C1F'
INK2 = '#16272B'
PAPER = '#EAEDE5'
PAPER2 = '#F4F5EE'
WHITE = '#F4F2EA'
MUT = '#526160'
LINE = '#C2CBC1'
TEAL = '#0A6E6D'
TEAL_L = '#57C3BC'
TEAL_PALE = '#D8E8E3'
AMBER = '#DD9626'
AMBER_L = '#F2BC5B'
AMBER_PALE = '#F6E7CB'
CORAL = '#B43C28'
CORAL_L = '#EF7B65'
CORAL_PALE = '#F4D8D0'
VIOLET = '#5B4EBF'
VIOLET_PALE = '#DFDBF4'
BLUE = '#2C68B5'
DARK_BG = '#0D171A'
DARK_GRID = '#1A2A2D'
DARK_MUT = '#93A6A4'

SANS = 'DM Sans 9pt'
DISP = 'Archivo Black'
MONO = 'JetBrains Mono'
SERIF = 'Libertinus Serif'


def esc(s):
    return html.escape(str(s), quote=True)


def fmt(v):
    return f'{v:.2f}'.rstrip('0').rstrip('.')


def txt(x, y, s, size=20, fill=INK, font=SANS, weight='400', anchor='start',
        ls=None, opacity=None, extra=''):
    a = [f'x="{fmt(x)}"', f'y="{fmt(y)}"', f'font-family="{font}"',
         f'font-size="{fmt(size)}"', f'font-weight="{weight}"', f'fill="{fill}"',
         f'text-anchor="{anchor}"']
    if ls is not None:
        a.append(f'letter-spacing="{ls}"')
    if opacity is not None:
        a.append(f'opacity="{opacity}"')
    if extra:
        a.append(extra)
    return f'<text {" ".join(a)}>{esc(s)}</text>'


def lines(x, y, rows, size=18, lh=None, fill=INK, font=SANS, weight='400',
          anchor='start', ls=None, opacity=None):
    lh = lh if lh is not None else size * 1.35
    out = []
    for i, row in enumerate(rows):
        out.append(txt(x, y + i * lh, row, size=size, fill=fill, font=font,
                       weight=weight, anchor=anchor, ls=ls, opacity=opacity))
    return ''.join(out)


def rect(x, y, w, h, fill='none', stroke=None, sw=1.2, rx=0, opacity=None, dash=None):
    a = [f'x="{fmt(x)}"', f'y="{fmt(y)}"', f'width="{fmt(w)}"', f'height="{fmt(h)}"',
         f'fill="{fill}"']
    if stroke:
        a += [f'stroke="{stroke}"', f'stroke-width="{fmt(sw)}"']
    if rx:
        a.append(f'rx="{fmt(rx)}"')
    if opacity is not None:
        a.append(f'opacity="{opacity}"')
    if dash:
        a.append(f'stroke-dasharray="{dash}"')
    return f'<rect {" ".join(a)}/>'


def line(x1, y1, x2, y2, stroke=INK, sw=1.5, dash=None, opacity=None, cap='round'):
    a = [f'x1="{fmt(x1)}"', f'y1="{fmt(y1)}"', f'x2="{fmt(x2)}"', f'y2="{fmt(y2)}"',
         f'stroke="{stroke}"', f'stroke-width="{fmt(sw)}"', f'stroke-linecap="{cap}"']
    if dash:
        a.append(f'stroke-dasharray="{dash}"')
    if opacity is not None:
        a.append(f'opacity="{opacity}"')
    return f'<line {" ".join(a)}/>'


def path(d, fill='none', stroke=INK, sw=2, dash=None, opacity=None, cap='round', join='round'):
    a = [f'd="{d}"', f'fill="{fill}"', f'stroke="{stroke}"', f'stroke-width="{fmt(sw)}"',
         f'stroke-linecap="{cap}"', f'stroke-linejoin="{join}"']
    if dash:
        a.append(f'stroke-dasharray="{dash}"')
    if opacity is not None:
        a.append(f'opacity="{opacity}"')
    return f'<path {" ".join(a)}/>'


def circle(cx, cy, r, fill='none', stroke=None, sw=1.5, opacity=None):
    a = [f'cx="{fmt(cx)}"', f'cy="{fmt(cy)}"', f'r="{fmt(r)}"', f'fill="{fill}"']
    if stroke:
        a += [f'stroke="{stroke}"', f'stroke-width="{fmt(sw)}"']
    if opacity is not None:
        a.append(f'opacity="{opacity}"')
    return f'<circle {" ".join(a)}/>'


def arrow(x1, y1, x2, y2, stroke=INK, sw=2, head=10, dash=None, opacity=None):
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    bx, by = x2 - ux * head * 0.9, y2 - uy * head * 0.9
    px, py = -uy, ux
    p1 = (x2, y2)
    p2 = (bx + px * head * 0.48, by + py * head * 0.48)
    p3 = (bx - px * head * 0.48, by - py * head * 0.48)
    out = line(x1, y1, bx, by, stroke=stroke, sw=sw, dash=dash, opacity=opacity)
    out += f'<polygon points="{fmt(p1[0])},{fmt(p1[1])} {fmt(p2[0])},{fmt(p2[1])} {fmt(p3[0])},{fmt(p3[1])}" fill="{stroke}"'
    if opacity is not None:
        out += f' opacity="{opacity}"'
    out += '/>'
    return out


def pill(x, y, w, h, label, fill=TEAL, text=WHITE, size=17, font=MONO, weight='600', rx=None):
    rx = h / 2 if rx is None else rx
    return (rect(x, y, w, h, fill=fill, rx=rx) +
            txt(x + w / 2, y + h / 2 + size * 0.34, label, size=size, fill=text,
                font=font, weight=weight, anchor='middle'))


def wave(x0, x1, yc, amp, cycles, phase=0.0, n=260):
    pts = []
    for i in range(n + 1):
        t = i / n
        x = x0 + (x1 - x0) * t
        y = yc - amp * math.sin(2 * math.pi * (cycles * t + phase))
        pts.append((x, y))
    return 'M ' + ' L '.join(f'{fmt(x)} {fmt(y)}' for x, y in pts)


def composite_wave(x0, x1, yc, amp, cycles, phase=0.0, n=300):
    pts = []
    for i in range(n + 1):
        t = i / n
        a = 2 * math.pi * (cycles * t + phase)
        v = math.sin(a) + 0.42 * math.sin(3 * a + 0.5) + 0.24 * math.sin(5 * a + 1.1)
        x = x0 + (x1 - x0) * t
        y = yc - amp * 0.68 * v
        pts.append((x, y))
    return 'M ' + ' L '.join(f'{fmt(x)} {fmt(y)}' for x, y in pts)


def logx(f, fmin, fmax, x0, x1):
    return x0 + (math.log10(f) - math.log10(fmin)) / (math.log10(fmax) - math.log10(fmin)) * (x1 - x0)


def bell_db(f, fc, gain, width_oct=0.7):
    return gain * math.exp(-0.5 * (math.log2(f / fc) / width_oct) ** 2)


def hpf_db(f, fc, order=2):
    # order 2 = 12 dB/oct, order 3 = 18, order 4 = 24
    return -10 * math.log10(1 + (fc / f) ** (2 * order))


def curve(fn, fmin, fmax, x0, x1, ymax, ymin, ytop, ybot, n=420, fmin_plot=None):
    f0 = fmin_plot or fmin
    pts = []
    for i in range(n + 1):
        f = 10 ** (math.log10(f0) + (math.log10(fmax) - math.log10(f0)) * i / n)
        v = max(ymin, min(ymax, fn(f)))
        x = logx(f, fmin, fmax, x0, x1)
        y = ytop + (ymax - v) / (ymax - ymin) * (ybot - ytop)
        pts.append(f'{fmt(x)} {fmt(y)}')
    return 'M ' + ' L '.join(pts)


def freq_axis(x0, x1, y, fmin, fmax, ticks=(20, 50, 100, 200, 500, 1000, 2000, 5000, 10000, 20000),
              color=MUT, size=15, labels=None, tick_h=5):
    out = line(x0, y, x1, y, stroke=LINE, sw=1.2)
    for f in ticks:
        x = logx(f, fmin, fmax, x0, x1)
        out += line(x, y, x, y + tick_h, stroke=color, sw=1.2)
        if labels is None or f in labels:
            lab = labels[f] if labels else (f'{f // 1000}k' if f >= 1000 else str(f))
            out += txt(x, y + tick_h + size + 1, lab, size=size, fill=color, font=MONO, anchor='middle')
    return out


def db_axis(x, ytop, ybot, vmax, vmin, ticks, color=MUT, size=15, labels=None, side='left'):
    out = ''
    for v in ticks:
        y = ytop + (vmax - v) / (vmax - vmin) * (ybot - ytop)
        out += line(x - 5, y, x, y, stroke=color, sw=1.2)
        if labels is None or v in labels:
            lab = labels[v] if labels else f'{v:+d}' if v > 0 else str(v)
            out += txt(x - 9, y + size * 0.34, lab, size=size, fill=color, font=MONO, anchor='end')
    return out


def fig(w, h, body, extra=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" '
            f'role="img" {extra}>{body}</svg>')
