"""Переклад PDF зі збереженням оригінального макета.

Зі сторінки прибирається лише текст (картинки й векторна графіка лишаються), а на ті самі місця
пишеться український текст шрифтами Liberation Serif / Liberation Sans, близькими до оригінальних.
"""
import pymupdf

FD = '/usr/share/fonts/truetype/liberation/'
FONTS = {
    'serif': FD + 'LiberationSerif-Regular.ttf', 'serifb': FD + 'LiberationSerif-Bold.ttf',
    'sans': FD + 'LiberationSans-Regular.ttf', 'sansb': FD + 'LiberationSans-Bold.ttf',
    'serifi': FD + 'LiberationSerif-Italic.ttf', 'serifbi': FD + 'LiberationSerif-BoldItalic.ttf',
    'sansi': FD + 'LiberationSans-Italic.ttf', 'sansbi': FD + 'LiberationSans-BoldItalic.ttf',
    'sym': '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',  # маркери ➢ тощо
}
_F = {k: pymupdf.Font(fontfile=v) for k, v in FONTS.items()}


def strip_text(doc, remove):
    """Прибирає спани, для яких remove(page_no, span) повертає True. Смуга посередині спану,
    щоб не зачепити сусідні рядки з тісним інтерліньяжем."""
    for pn, page in enumerate(doc):
        n = 0
        for b in page.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                for s in l['spans']:
                    if not s['text'].strip() or not remove(pn, s):
                        continue
                    x0, y0, x1, y1 = s['bbox']
                    h = y1 - y0
                    if l['dir'][0] < 0.99:  # повернутий текст не чіпаємо
                        continue
                    page.add_redact_annot(pymupdf.Rect(x0 + 0.3, y0 + h * 0.4, x1 - 0.3, y0 + h * 0.6), fill=False)
                    n += 1
        if n:
            page.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE,
                                  graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
                                  text=pymupdf.PDF_REDACT_TEXT_REMOVE)


class Writer:
    def __init__(self, page, color=(0, 0, 0)):
        self.page, self.color = page, color
        self.overflow = []
        # шрифти вбудовуються лише ті, що справді використано на сторінці (інакше файл роздувається)
        if not getattr(page, '_ua_fonts', None):
            page._ua_fonts = set()
            orig = page.insert_text

            def insert_text(pos, text, fontname='helv', **kw):
                if fontname in FONTS and fontname not in page._ua_fonts:
                    page.insert_font(fontname=fontname, fontfile=FONTS[fontname])
                    page._ua_fonts.add(fontname)
                return orig(pos, text, fontname=fontname, **kw)
            page.insert_text = insert_text

    def width(self, text, font, size):
        return _F[font].text_length(text, fontsize=size)

    def line(self, x, y, text, size=9, font='serif', align='left', tracking=0):
        if tracking:
            for ch in text:
                self.page.insert_text((x, y), ch, fontname=font, fontsize=size, color=self.color)
                x += self.width(ch, font, size) + tracking
            return
        w = self.width(text, font, size)
        if align == 'center':
            x -= w / 2
        elif align == 'right':
            x -= w
        self.page.insert_text((x, y), text, fontname=font, fontsize=size, color=self.color)

    def wrap(self, text, width, font, size, first=0):
        out = []
        for hard in text.split('\n'):
            cur = ''
            for word in hard.split(' '):
                cand = (cur + ' ' + word) if cur else word
                if self.width(cand, font, size) <= width - (first if not out else 0) or not cur:
                    cur = cand
                else:
                    out.append(cur)
                    cur = word
            out.append(cur)
        return out

    def para(self, x, y, w, text, size=9, lh=None, font='serif', justify=False, maxy=None, lead=None, indent=0):
        """Абзац з перенесенням слів; y це базова лінія першого рядка. Повертає наступну базову лінію.
        lead: жирний початок абзацу (номер кроку, «Примітка:»)."""
        lh = lh or size * 1.2
        first = indent
        if lead:
            bf = font + 'b'
            self.page.insert_text((x + indent, y), lead, fontname=bf, fontsize=size, color=self.color)
            first = indent + self.width(lead + ' ', bf, size)
        lines = self.wrap(text, w, font, size, first)
        for i, ln in enumerate(lines):
            xs = x + (first if i == 0 else 0)
            if justify and i < len(lines) - 1 and ' ' in ln:
                words = ln.split(' ')
                gap = (w - (xs - x) - sum(self.width(t, font, size) for t in words)) / max(1, len(words) - 1)
                xx = xs
                for t in words:
                    self.page.insert_text((xx, y), t, fontname=font, fontsize=size, color=self.color)
                    xx += self.width(t, font, size) + gap
            else:
                self.page.insert_text((xs, y), ln, fontname=font, fontsize=size, color=self.color)
            y += lh
        if maxy and y - lh > maxy + 0.5:
            self.overflow.append((text[:40], round(y - lh, 1), maxy))
        return y

    def items(self, x, y, w, items, marker='•', ind=14, size=9, lh=None, font='serif', mx=None, maxy=None):
        """Список: маркер на x (або mx), текст з відступом ind."""
        lh = lh or size * 1.2
        for it in items:
            self.page.insert_text((x if mx is None else mx, y), marker, fontname=font, fontsize=size, color=self.color)
            y = self.para(x + ind, y, w - ind, it, size, lh, font)
        if maxy and y - lh > maxy + 0.5:
            self.overflow.append((items[0][:40], round(y - lh, 1), maxy))
        return y
