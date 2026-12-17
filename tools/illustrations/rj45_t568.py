"""Схеми обтиску RJ45 за T568A і T568B для тексту під картками розділу «вита пара».

python3 tools/illustrations/rj45_t568.py public/media/illustrations
"""
import sys
from pathlib import Path

C = {'orange': '#f08a24', 'green': '#2e9e48', 'blue': '#1f6fd1', 'brown': '#8a5a2b'}
NAME = {'orange': 'оранжевий', 'green': 'зелений', 'blue': 'синій', 'brown': 'коричневий'}
# (колір, смугастий білий?) для контактів 1..8
T568B = [('orange', 1), ('orange', 0), ('green', 1), ('blue', 0), ('blue', 1), ('green', 0), ('brown', 1), ('brown', 0)]
T568A = [('green', 1), ('green', 0), ('orange', 1), ('blue', 0), ('blue', 1), ('orange', 0), ('brown', 1), ('brown', 0)]

W, H = 400, 520
X0, STEP = 116, 24          # x першого контакту, крок між контактами
FONT = 'Archivo,Arial,Helvetica,sans-serif'


def wire(x1, y1, x2, y2, color, striped):
    d = f'M{x1},{y1} L{x1},{y1 + 40} C{x1},{y1 + 110} {x2},{y2 - 70} {x2},{y2}'
    out = [f'<path d="{d}" fill="none" stroke="#000" stroke-opacity=".22" stroke-width="13" stroke-linecap="round"/>']
    if striped:
        out.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"/>')
        out.append(f'<path d="{d}" fill="none" stroke="{C[color]}" stroke-width="10" stroke-dasharray="7 7"/>')
    else:
        out.append(f'<path d="{d}" fill="none" stroke="{C[color]}" stroke-width="10" stroke-linecap="round"/>')
    return out


def swatch(x, y, color, striped):
    if striped:
        return (f'<rect x="{x}" y="{y}" width="26" height="12" rx="3" fill="#fff" stroke="#b9c2ce"/>'
                f'<rect x="{x + 4}" y="{y}" width="6" height="12" fill="{C[color]}"/>'
                f'<rect x="{x + 16}" y="{y}" width="6" height="12" fill="{C[color]}"/>')
    return f'<rect x="{x}" y="{y}" width="26" height="12" rx="3" fill="{C[color]}"/>'


def svg(name, pins):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" font-family="{FONT}">',
         f'<title>Схема обтиску RJ45 за стандартом {name}: кольори пар на контактах 1–8</title>',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         f'<text x="{W / 2}" y="34" font-size="22" font-weight="700" fill="#1a2b45" text-anchor="middle">{name}</text>']
    # Корпус вилки RJ45 (вид з боку контактів, засувка знизу)
    s.append('<rect x="92" y="56" width="216" height="150" rx="10" fill="#eef3f8" stroke="#9fb0c4" stroke-width="2"/>')
    s.append('<rect x="132" y="206" width="136" height="22" rx="4" fill="#dfe7f0" stroke="#9fb0c4" stroke-width="2"/>')
    for i, (color, striped) in enumerate(pins):
        x = X0 + i * STEP
        s.append(f'<rect x="{x - 6}" y="64" width="12" height="34" rx="2" fill="#d9b44a" stroke="#a88520"/>')
        s.append(f'<text x="{x}" y="120" font-size="15" font-weight="700" fill="#1a2b45" text-anchor="middle">{i + 1}</text>')
    # Проводи: від контактів униз до оболонки кабелю
    for i, (color, striped) in enumerate(pins):
        x = X0 + i * STEP
        xe = 172 + i * 8
        s += wire(x, 130, xe, 330, color, striped)
    s.append('<rect x="160" y="322" width="80" height="44" rx="8" fill="#5c6b80"/>')
    s.append('<text x="200" y="349" font-size="12" fill="#fff" text-anchor="middle">кабель</text>')
    # Легенда: 2 колонки по 4 контакти
    for i, (color, striped) in enumerate(pins):
        col, row = divmod(i, 4)
        x, y = 28 + col * 190, 396 + row * 28
        label = f'біло-{NAME[color]}' if striped else NAME[color]
        s.append(f'<text x="{x}" y="{y + 11}" font-size="15" font-weight="700" fill="#1a2b45">{i + 1}</text>')
        s.append(swatch(x + 18, y, color, striped))
        s.append(f'<text x="{x + 52}" y="{y + 11}" font-size="14" fill="#33465f">{label}</text>')
    s.append('</svg>')
    return ''.join(s)


out = Path(sys.argv[1])
for name, pins, fn in (('T568A', T568A, 'rj45-t568a.svg'), ('T568B', T568B, 'rj45-t568b.svg')):
    (out / fn).write_text(svg(name, pins), encoding='utf-8')
    print(out / fn)
