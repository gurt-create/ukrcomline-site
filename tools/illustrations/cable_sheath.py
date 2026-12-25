"""Cross-sections of three Odeskabel optical cables (ОКТ-Д, ОКТ8-М, ОКТБг-М) with the outer sheath marked,
for the «Оболонка оптичного кабелю» card on /korysno-znaty/.
Construction follows the manufacturer's pictures in public/media/odeskabel/.
Usage: python3 tools/illustrations/cable_sheath.py public/media/illustrations"""
import math
import sys

INK, MUTE, SHEATH, RED = '#13213a', '#56677f', '#2b3442', '#d71920'
FIBRES = ['#2a64c8', '#f28c28', '#2ea44f', '#8b5a2b', '#7a8590', '#d71920']  # TIA-598


def circle(x, y, r, fill, stroke='none', w=0, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"{extra}/>'


def text(x, y, s, size=24, weight=600, fill=INK, anchor='middle'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{s}</text>'


def tube(x, y, r=36):
    """Central tube with six fibres."""
    out = circle(x, y, r, '#f4f8fd', '#9db7d6', 5)
    for i, c in enumerate(FIBRES):
        a = math.radians(60 * i - 90)
        out += circle(x + 18 * math.cos(a), y + 18 * math.sin(a), 7.5, c)
    return out


def callout(x1, y1, x2, y2, label, lx, ly):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{RED}" stroke-width="2.5"/>'
            + circle(x2, y2, 5, RED, '#fff', 1.5) + text(lx, ly, label, 24, 700, RED))


def picture():
    y, xs = 212, (130, 380, 630)
    o = ''
    # ОКТ-Д: two dielectric rods in the sheath
    x = xs[0]
    o += circle(x, y, 88, SHEATH) + tube(x, y)
    for d in (-61, 61):
        o += circle(x + d, y, 15, '#efe6c4', '#cdbf8a', 2)
    o += callout(x, 78, x, y - 62, 'оболонка', x, 66)
    # ОКТ8-М: steel messenger wire above the cable, one common sheath
    x, yc, yt = xs[1], y + 24, y - 88
    o += f'<rect x="{x - 15}" y="{yt}" width="30" height="{yc - yt}" fill="{SHEATH}"/>' + circle(x, yc, 64, SHEATH) + circle(x, yt, 40, SHEATH) + tube(x, yc)
    for dx, dy in [(0, 0)] + [(16 * math.cos(math.radians(60 * i)), 16 * math.sin(math.radians(60 * i))) for i in range(6)]:
        o += circle(x + dx, yt + dy, 8, '#c3cbd6', '#7f8a99', 1.5)
    o += callout(x, 66, x, yt - 16, 'сталевий трос', x, 54)
    # ОКТБг-М: corrugated steel tape and two steel wires under the sheath
    x = xs[2]
    pts = ' '.join(f'{x + (57 + 3 * math.cos(24 * t)) * math.cos(t):.1f},{y + (57 + 3 * math.cos(24 * t)) * math.sin(t):.1f}'
                   for t in (2 * math.pi * i / 360 for i in range(360)))
    o += circle(x, y, 88, SHEATH) + f'<polygon points="{pts}" fill="#fff" stroke="#3fb0ac" stroke-width="7" stroke-linejoin="round"/>' + tube(x, y)
    for d in (-71, 71):
        o += circle(x + d, y, 7, '#c3cbd6', '#7f8a99', 1.5)
    o += callout(x, 78, x, y - 57, 'сталева броня', x, 66)
    for x, name, where in zip(xs, ('ОКТ-Д', 'ОКТ8-М', 'ОКТБг-М'), ('на опорах', 'на опорах', 'у ґрунті')):
        o += text(x, 348, name, 28, 700) + text(x, 380, where, 24, 400, MUTE)
    title = 'Оптичні кабелі в розрізі: ОКТ-Д з двома стрижнями в оболонці, ОКТ8-М зі сталевим тросом, ОКТБг-М зі сталевою бронею під оболонкою'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 410" width="760" height="410" role="img" '
            f'font-family="Archivo,Arial,Helvetica,sans-serif"><title>{title}</title><rect width="760" height="410" fill="#fff"/>{o}</svg>\n')


if __name__ == '__main__':
    with open(f'{sys.argv[1]}/obolonka-optychnoho-kabeliu.svg', 'w', encoding='utf-8') as f:
        f.write(picture())
