"""Helpers to reuse drawings from the original PDFs.

clean(pdf, page, rect, out_png, dpi=220) renders a region with its text removed (vector lines and images stay)
and returns the removed text lines as [(x%, y%, text)] relative to the region, so Ukrainian labels can be
placed over the drawing in HTML (see lib.labelled)."""
import pymupdf as fitz
def clean(pdf,page,rect,out,dpi=220,keep=()):
    d=fitz.open(pdf); p=d[page]; r=fitz.Rect(rect)
    lines=[]
    for b in p.get_text('dict',clip=r)['blocks']:
        for l in b.get('lines',[]):
            t=''.join(s['text'] for s in l['spans']).strip()
            if not t or any(k in t for k in keep): continue
            bb=fitz.Rect(l['bbox'])
            if not r.intersects(bb): continue
            lines.append(((bb.x0-r.x0)/r.width*100,(bb.y0-r.y0)/r.height*100,(bb.x1-r.x0)/r.width*100,t))
            p.add_redact_annot(bb)
    p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE,graphics=fitz.PDF_REDACT_LINE_ART_NONE)
    p.get_pixmap(clip=r,dpi=dpi).save(out)
    return lines
if __name__=='__main__':
    import sys
    for x0,y0,x1,t in clean(sys.argv[1],int(sys.argv[2]),[float(v) for v in sys.argv[3].split(',')],sys.argv[4]):
        print(f'{x0:.1f},{y0:.1f},{x1:.1f}\t{t}')
