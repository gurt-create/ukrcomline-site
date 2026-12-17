"""Порядкова заміна тексту в PDF: кожен запис прибирає спани в заданій смузі (базова лінія, діапазон x)
і пише на їхньому місці новий текст тим самим кеглем і накресленням (Liberation Serif/Sans)."""
import pymupdf
from overlay import strip_text, Writer


def R(y, text, x0=0, x1=10000, **o):
    """y: базова лінія або (перша, остання) для абзацу; text: рядок або список рядків (по рядку на базову лінію)."""
    return (y if isinstance(y, tuple) else (y, y), text, x0, x1, o)


def _font(span, o):
    f = span['font']
    fam = o.get('fam') or ('sans' if 'Arial' in f or 'Helvet' in f else 'serif')
    b = o.get('bold', 'Bold' in f)
    i = o.get('italic', 'Italic' in f or 'BoldIt' in f)
    return fam + ('b' if b else '') + ('i' if i else '')


def build(src, out, spec, title, keep=('Symbol', 'Courier', 'TTD'), extra=None, tol=1.6):
    doc = pymupdf.open(src)
    hits = {}  # (pn, idx) -> spans

    def match(pn, s):
        kept = s['font'].startswith(keep)
        x, y = s['origin']
        for i, (yy, text, x0, x1, o) in enumerate(spec.get(pn, [])):
            if kept and not o.get('sym'):
                continue
            if yy[0] - tol <= y <= yy[1] + tol and x0 <= x < x1:
                hits.setdefault((pn, i), []).append(s)
                return True
        return False

    # спершу збираємо відомості про спани (до видалення)
    for pn in spec:
        for b in doc[pn].get_text('dict')['blocks']:
            for l in b.get('lines', []):
                for s in l['spans']:
                    if s['text'].strip():
                        match(pn, s)
    strip_text(doc, lambda pn, s: any(s in v for k, v in hits.items() if k[0] == pn))
    ov = []
    for pn, items in spec.items():
        w = Writer(doc[pn])
        for i, (yy, text, x0, x1, o) in enumerate(items):
            ss = sorted(hits.get((pn, i), []), key=lambda s: (s['origin'][1], s['origin'][0]))
            ss = [s for s in ss if not s['font'].startswith(keep)] or ss
            if not ss:
                ov.append((pn, 'NO MATCH', text if isinstance(text, str) else text[0]))
                continue
            if text is None:
                continue
            s0 = ss[0]
            size = o.get('size', s0['size'])
            font = _font(s0, o)
            x = o.get('x', min(s['origin'][0] for s in ss))
            bls = sorted({round(s['origin'][1], 1) for s in ss})
            lh = o.get('lh') or ((bls[-1] - bls[0]) / (len(bls) - 1) if len(bls) > 1 else size * 1.18)
            y = o.get('y', bls[0])
            if 'sc' in o:  # капітель: великі літери першого розміру, решта меншого
                big, small = o['sc']
                for k, word in enumerate(text.split(' ')):
                    if k:
                        x += w.width(' ', font, small)
                    head, tail = (word, '') if word[0].isdigit() else (word[0], word[1:])
                    w.line(x, y, head, big, font)
                    x += w.width(head, font, big)
                    if tail:
                        w.line(x, y, tail.upper(), small, font)
                        x += w.width(tail.upper(), font, small)
                continue
            if isinstance(text, list):
                for k, t in enumerate(text):
                    w.line(x, bls[k] if k < len(bls) else bls[-1] + lh * (k - len(bls) + 1), t, size, font)
                continue
            if 'w' in o:
                ny = w.para(x, y, o['w'], text, size, lh, font, justify=o.get('justify', False))
                if ny - lh > o.get('maxy', bls[-1]) + 0.5:
                    ov.append((pn, text[:40], round(ny - lh, 1), o.get('maxy', bls[-1])))
                continue
            al = o.get('align', 'left')
            if al == 'right':
                x = o.get('x', max(s['bbox'][2] for s in ss))
            elif al == 'center':
                x = o.get('x', (min(s['bbox'][0] for s in ss) + max(s['bbox'][2] for s in ss)) / 2)
            w.line(x, y, text, size, font, al)
            for ax, at in o.get('also', []):
                w.line(ax, y, at, size, font)
            if al == 'left' and 'lim' in o and x + w.width(text, font, size) > o['lim']:
                ov.append((pn, text[:40], 'too wide', round(x + w.width(text, font, size), 1), o['lim']))
        ov += [(pn,) + t for t in w.overflow]
    if extra:
        extra(doc)
    doc.set_metadata({'title': title, 'author': '', 'subject': '', 'keywords': '', 'creator': '', 'producer': ''})
    doc.subset_fonts()
    doc.save(out, garbage=4, deflate=True)
    print('saved', out, 'overflow:', ov)
