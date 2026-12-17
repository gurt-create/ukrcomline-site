"""Переклад PDF блоками: для кожного текстового блоку оригіналу задається український текст, а положення,
кегль, інтерліньяж, колір і жирність беруться з самого блоку. Див. overlay.py."""
import re
import statistics
import pymupdf
from overlay import strip_text, Writer

BOLD = re.compile('Bold|Heavy|Black', re.I)


def _rgb(c):
    return ((c >> 16 & 255) / 255, (c >> 8 & 255) / 255, (c & 255) / 255)


def layout(page):
    """Параметри кожного текстового блоку сторінки: {id: dict}."""
    out = {}
    for bi, b in enumerate(page.get_text('dict')['blocks']):
        if b['type'] != 0:
            continue
        lines = [l for l in b['lines'] if ''.join(s['text'] for s in l['spans']).strip()]
        if not lines:
            continue
        s0 = lines[0]['spans'][0]
        for s in lines[0]['spans']:
            if s['text'].strip():
                s0 = s
                break
        ys = [l['spans'][0]['origin'][1] for l in lines]
        diffs = [b - a for a, b in zip(ys, ys[1:]) if b - a > 1]
        c = s0['color']
        out[bi] = dict(
            x=min(l['bbox'][0] for l in lines), y=ys[0], size=round(s0['size'], 2),
            lh=statistics.median(diffs) if diffs else s0['size'] * 1.2,
            w=max(l['bbox'][2] for l in lines) - min(l['bbox'][0] for l in lines),
            bold=bool(BOLD.search(s0['font'])), font=s0['font'],
            color=((c >> 16 & 255) / 255, (c >> 8 & 255) / 255, (c & 255) / 255),
            x1=max(l['bbox'][2] for l in lines), lines=len(lines), bbox=b['bbox'],
            pos=[(l['bbox'][0], l['spans'][0]['origin'][1]) for l in lines],
            spans=[(s['bbox'][0], s['origin'][1]) for l in lines for s in l['spans'] if s['text'].strip()],
            scol=[_rgb(s['color']) for l in lines for s in l['spans'] if s['text'].strip()])
    return out


def render(w, L, text, o, fam):
    """Малює текст блоку. o: перевизначення (x, y, w, size, lh, bold, align, slack, ind, pg, maxy, font)."""
    x, y = o.get('x', L['x']), o.get('y', L['y'])
    size, lh = o.get('size', L['size']), o.get('lh', L['lh'])
    font = o.get('font', fam + ('b' if o.get('bold', L['bold']) else ''))
    if isinstance(text, list):  # по рядку оригіналу на кожен елемент, у тих самих місцях
        w.color = o.get('color', L['color'])
        n = len(L['spans' if o.get('spans') else 'pos'])
        if n != len(text):
            w.overflow.append(('COUNT ' + text[0][:30], len(text), n))
        for k, ((lx, ly), t) in enumerate(zip(L['spans' if o.get('spans') else 'pos'], text)):
            if t:
                if o.get('spans') and 'color' not in o:
                    w.color = L['scol'][k]
                w.line(lx, ly, t, size, font)
        return y
    width = o.get('w', L['w'] + o.get('slack', 4))
    w.color = o.get('color', L['color'])
    align = o.get('align')
    pg = o.get('pg', lh * 0.5)
    for para in text.split('\n'):
        if para == '':
            y += pg
            continue
        if align in ('center', 'right'):
            cx = x + width / 2 if align == 'center' else x + width
            for ln in w.wrap(para, width, font, size):
                w.line(cx, y, ln, size, font, align=align)
                y += lh
            continue
        lead = None
        m = re.match(r'\*\*(.+?)\*\*\s*(.*)', para)
        if m:
            lead, para = m.group(1), m.group(2)
        nm = re.match(r'(\d+(?:\.\d+)+\.?)\s+(.*)', para) if o.get('nind') and not lead else None
        if nm:
            w.line(x, y, nm.group(1), size, fam + 'b' if o.get('mb') else font)
            y = w.para(x, y, width, nm.group(2), size, lh, font, indent=o['nind'],
                       justify=o.get('justify', False))
            continue
        mk = re.match(r'([•\-–]|\d+\.|\d+\.\d+)\s+(.*)', para) if o.get('list', True) and not lead else None
        if mk and o.get('ind'):
            w.line(x, y, mk.group(1), size, fam + 'b' if o.get('mb') else font)
            y = w.para(x + o['ind'], y, width - o['ind'], mk.group(2), size, lh, font)
        else:
            y = w.para(x, y, width, para, size, lh, font, lead=lead, justify=o.get('justify', False))
    if o.get('maxy') and y - lh > o['maxy'] + 0.5:
        w.overflow.append((text[:40], round(y - lh, 1), o['maxy']))
    return y


def build(src, out, spec, fam_of, title, extra=None, remove=None):
    """spec: {page_no: {block_id: text | [рядки] | (text, opts) | None}}; None лише прибирає блок.
    Прибирається текст тільки з блоків, названих у spec (і те, що поверне remove(pn, span)).
    fam_of(fontname) -> 'sans' | 'serif'. extra(doc, writers) домальовує решту."""
    doc = pymupdf.open(src)
    lay = {pn: layout(doc[pn]) for pn in spec}
    boxes = {pn: [pymupdf.Rect(lay[pn][b]['bbox']) for b in blocks] for pn, blocks in spec.items()}

    def rm(pn, s):
        r = pymupdf.Rect(s['bbox'])
        c = pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)
        return any(b.contains(c) for b in boxes.get(pn, [])) or bool(remove and remove(pn, s))
    strip_text(doc, rm)
    ov, writers = [], {}
    for pn, blocks in spec.items():
        w = writers[pn] = Writer(doc[pn])
        for bid, val in blocks.items():
            if val is None:
                continue
            text, o = val if isinstance(val, tuple) else (val, {})
            L = lay[pn][bid]
            render(w, L, text, o, o.get('fam', fam_of(L['font'])))
        ov += [(pn,) + t for t in w.overflow]
    if extra:
        extra(doc, writers)
    doc.set_metadata({'title': title, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': ''})
    doc.subset_fonts()
    doc.save(out, garbage=4, deflate=True)
    print('saved', out, 'overflow:', ov)
