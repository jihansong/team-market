# -*- coding: utf-8 -*-
"""이노시뮬레이션 IM + Teaser 빌더 (python-pptx)
스펙: CLAUDE.md §0~§6  ·  A4 가로 · 맑은고딕/Arial Narrow · 음슴체 · 10pt 이상 · CI 교보증권+이노시뮬레이션
"""
from pptx import Presentation
from pptx.util import Mm, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

# ---------- 팔레트 ----------
NAVY   = RGBColor(0x0B,0x25,0x45)
KYOBO  = RGBColor(0x0A,0x3D,0x8F)
INO    = RGBColor(0x00,0x72,0xC6)
INO2   = RGBColor(0x00,0xA3,0xA3)
INK    = RGBColor(0x1A,0x22,0x30)
MUTED  = RGBColor(0x5B,0x66,0x77)
LINE   = RGBColor(0xD7,0xDD,0xE6)
SOFT   = RGBColor(0xF3,0xF6,0xFB)
SOFT2  = RGBColor(0xEA,0xF2,0xFB)
WHITE  = RGBColor(0xFF,0xFF,0xFF)
ACCENT = RGBColor(0xE8,0x71,0x1A)
GOOD   = RGBColor(0x1F,0x9D,0x57)
BAD    = RGBColor(0xD2,0x3B,0x3B)

KFONT = "맑은 고딕"
EFONT = "Arial Narrow"

# A4 가로
PW, PH = 297.0, 210.0
ML = 16.0   # 좌 여백
MR = 16.0   # 우 여백 (= 좌, 좌우 비율 1:1)
CW = PW - ML - MR

def set_font(run, name=KFONT, size=10, bold=False, color=INK, italic=False):
    run.font.size = Pt(size); run.font.bold = bold; run.font.italic = italic
    run.font.color.rgb = color; run.font.name = name
    rPr = run._r.get_or_add_rPr()
    for tag in ('a:latin','a:ea','a:cs'):
        el = rPr.find(qn(tag))
        if el is None:
            el = rPr.makeelement(qn(tag), {}); rPr.append(el)
        el.set('typeface', name)

def rect(slide, x, y, w, h, fill=None, line=None, line_w=0.75, rounded=False, shadow=False):
    shp = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE,
        Mm(x), Mm(y), Mm(w), Mm(h))
    if rounded:
        try: shp.adjustments[0] = 0.06
        except Exception: pass
    if fill is None: shp.fill.background()
    else: shp.fill.solid(); shp.fill.fore_color.rgb = fill
    if line is None: shp.line.fill.background()
    else: shp.line.color.rgb = line; shp.line.width = Pt(line_w)
    shp.shadow.inherit = False
    return shp

def txt(slide, x, y, w, h, runs, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, sp_after=2, line_sp=1.0):
    """runs: list of paragraphs; each paragraph = list of (text,opts)"""
    tb = slide.shapes.add_textbox(Mm(x), Mm(y), Mm(w), Mm(h)); tf = tb.text_frame
    tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left=Mm(1); tf.margin_right=Mm(1); tf.margin_top=Mm(0.5); tf.margin_bottom=Mm(0.5)
    for i, para in enumerate(runs):
        p = tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.alignment = align; p.space_after = Pt(sp_after); p.space_before = Pt(0)
        p.line_spacing = line_sp
        for t, o in para:
            r = p.add_run(); r.text = t
            set_font(r, o.get('f',KFONT), o.get('s',10), o.get('b',False), o.get('c',INK), o.get('i',False))
    return tb

def P(*runs): return list(runs)
def R(text, **o): return (text, o)

# ---------- 크롬 (CI 머리말 + 꼬리말) ----------
def chrome(slide, page_no, total, conf="STRICTLY CONFIDENTIAL"):
    # 이노시뮬레이션 (좌)
    rect(slide, ML, 9.0, 5.2, 5.2, fill=INO, rounded=True)
    txt(slide, ML+6.0, 7.0, 90, 9,
        P(P(R("이노시뮬레이션 ", f=KFONT, s=12, b=True, c=INO),
            R("INNOSIMULATION", f=EFONT, s=7.5, b=True, c=MUTED))),
        anchor=MSO_ANCHOR.MIDDLE)
    # 교보증권 (우)
    txt(slide, PW-MR-70, 7.0, 64, 9,
        P(P(R("교보증권  ", f=KFONT, s=11.5, b=True, c=KYOBO),
            R("KYOBO SECURITIES", f=EFONT, s=7.5, b=True, c=MUTED))),
        align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    rect(slide, PW-MR-5.2, 9.0, 5.2, 5.2, fill=KYOBO, rounded=True)
    rect(slide, ML, 15.2, CW, 0.5, fill=NAVY)
    # 꼬리말
    rect(slide, ML, PH-9.5, CW, 0.3, fill=LINE)
    txt(slide, ML, PH-9.0, 180, 6,
        P(P(R(conf+" — 본 자료는 비밀유지 대상이며 무단 배포·복제를 금함", f=KFONT, s=8, b=True, c=NAVY))),
        anchor=MSO_ANCHOR.MIDDLE)
    txt(slide, PW-MR-60, PH-9.0, 60, 6,
        P(P(R(f"이노시뮬레이션 IM  ·  {page_no:02d} / {total:02d}", f=EFONT, s=8, c=MUTED))),
        align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)

def sec_head(slide, kicker, title):
    txt(slide, ML, 18.5, CW, 6, P(P(R(kicker, f=EFONT, s=9, b=True, c=KYOBO))))
    txt(slide, ML, 22.5, CW, 11, P(P(R(title, f=KFONT, s=16, b=True, c=NAVY))))
    rect(slide, ML, 34.0, 26, 1.1, fill=INO)

# ---------- 블록 렌더러 ----------
def kpi_row(slide, y, items, h=22):
    n=len(items); gap=4; w=(CW-gap*(n-1))/n
    for i,(v,sub,l) in enumerate(items):
        x=ML+i*(w+gap)
        rect(slide,x,y,w,h, fill=WHITE, line=LINE, rounded=True)
        txt(slide,x+3,y+3,w-6,10, P(P(R(v,f=EFONT,s=20,b=True,c=NAVY), R(sub,f=KFONT,s=10,b=True,c=INO))))
        txt(slide,x+3,y+h-8,w-6,7, P(P(R(l,f=KFONT,s=9,c=MUTED))))
    return y+h+4

def cards_grid(slide, y, items, cols=3, ch=33, gap=4, tint=None):
    rows=(len(items)+cols-1)//cols; w=(CW-gap*(cols-1))/cols
    for idx,(t,body) in enumerate(items):
        r=idx//cols; c=idx%cols; x=ML+c*(w+gap); yy=y+r*(ch+gap)
        rect(slide,x,yy,w,ch, fill=tint or WHITE, line=LINE, rounded=True)
        rect(slide,x,yy,1.4,ch, fill=INO, rounded=False)
        txt(slide,x+4,yy+2.5,w-7,8, P(P(R(t,f=KFONT,s=11,b=True,c=NAVY))))
        if isinstance(body,list):
            paras=[P(R("· ",f=KFONT,s=9.5,c=INO), R(b,f=KFONT,s=9.5,c=INK)) for b in body]
            txt(slide,x+4,yy+9.5,w-7,ch-11, paras, sp_after=1.5, line_sp=1.0)
        else:
            txt(slide,x+4,yy+9.5,w-7,ch-11, P(P(R(body,f=KFONT,s=9.5,c=MUTED))), line_sp=1.05)
    return y+rows*(ch+gap)

def bullets(slide, x, y, w, items, size=10, h=None, color=INK):
    paras=[]
    for it in items:
        if isinstance(it,tuple):
            paras.append(P(R("▪ ",f=KFONT,s=size,c=INO), R(it[0],f=KFONT,s=size,b=True,c=NAVY), R(it[1],f=KFONT,s=size,c=color)))
        else:
            paras.append(P(R("▪ ",f=KFONT,s=size,c=INO), R(it,f=KFONT,s=size,c=color)))
    txt(slide,x,y,w,h or 100, paras, sp_after=3, line_sp=1.05)

def table(slide, y, headers, rows, widths, x=None, fs=9.3, hh=7.5, rh=7.0):
    x = ML if x is None else x
    tot=sum(widths); scale=(CW if x==ML else (PW-MR-x))/tot if False else None
    # widths in mm directly
    full=sum(widths)
    tbl_shape = slide.shapes.add_table(len(rows)+1, len(headers), Mm(x), Mm(y), Mm(full), Mm(hh+rh*len(rows)))
    tbl=tbl_shape.table
    tbl.first_row=False; tbl.horz_banding=False
    for ci,wv in enumerate(widths): tbl.columns[ci].width=Mm(wv)
    tbl.rows[0].height=Mm(hh)
    for ri in range(len(rows)): tbl.rows[ri+1].height=Mm(rh)
    # header
    for ci,htext in enumerate(headers):
        cell=tbl.cell(0,ci); cell.fill.solid(); cell.fill.fore_color.rgb=NAVY
        cell.margin_left=Mm(2); cell.margin_right=Mm(2); cell.margin_top=Mm(0.6); cell.margin_bottom=Mm(0.6)
        cell.vertical_anchor=MSO_ANCHOR.MIDDLE
        p=cell.text_frame.paragraphs[0]; p.alignment=PP_ALIGN.CENTER if ci>0 else PP_ALIGN.LEFT
        rr=p.add_run(); rr.text=htext; set_font(rr,KFONT,fs,True,WHITE)
    for ri,row in enumerate(rows):
        for ci,val in enumerate(row):
            cell=tbl.cell(ri+1,ci); cell.fill.solid()
            cell.fill.fore_color.rgb = SOFT if ri%2 else WHITE
            cell.margin_left=Mm(2); cell.margin_right=Mm(2); cell.margin_top=Mm(0.4); cell.margin_bottom=Mm(0.4)
            cell.vertical_anchor=MSO_ANCHOR.MIDDLE
            p=cell.text_frame.paragraphs[0]
            p.alignment=PP_ALIGN.LEFT if ci==0 else PP_ALIGN.RIGHT
            color=INK; bold=False; f=EFONT if ci>0 else KFONT
            if isinstance(val,str) and val.startswith('!'):  # 음수 강조
                val=val[1:]; color=BAD; bold=True
            elif isinstance(val,str) and val.startswith('+') and ci>0:
                color=GOOD; bold=True
            rr=p.add_run(); rr.text=val; set_font(rr,f,fs,bold,color)
    return y + hh + rh*len(rows)

def callout(slide, y, head, body, color=ACCENT, h=15):
    rect(slide, ML, y, CW, h, fill=RGBColor(0xFF,0xF7,0xF0) if color==ACCENT else RGBColor(0xF0,0xFA,0xF4), rounded=True)
    rect(slide, ML, y, 1.6, h, fill=color)
    txt(slide, ML+5, y+1.5, CW-9, h-3,
        P(P(R(head+" ",f=KFONT,s=10.5,b=True,c=color), R(body,f=KFONT,s=10,c=INK))),
        anchor=MSO_ANCHOR.MIDDLE, line_sp=1.05)
    return y+h+3

# ---------- 프레젠테이션 골격 ----------
def new_prs():
    prs=Presentation(); prs.slide_width=Mm(PW); prs.slide_height=Mm(PH)
    return prs
def blank(prs): return prs.slides.add_slide(prs.slide_layouts[6])

def cover(prs, doc_label, title_lines, subtitle, chips):
    s=blank(prs)
    rect(s,0,0,PW,PH, fill=NAVY)
    rect(s,0,0,PW,3.2, fill=INO)
    rect(s,0,PH-3.2,PW,3.2, fill=ACCENT)
    # CI
    txt(s,22,18,140,10, P(P(R("이노시뮬레이션",f=KFONT,s=15,b=True,c=WHITE))),)
    txt(s,22,26,140,6, P(P(R("INNOSIMULATION CO., LTD.  ·  KOSDAQ 274400",f=EFONT,s=8.5,c=RGBColor(0xAA,0xC4,0xE6)))))
    txt(s,PW-22-90,18,90,10, P(P(R("교보증권",f=KFONT,s=13,b=True,c=WHITE))), align=PP_ALIGN.RIGHT)
    txt(s,PW-22-90,26,90,6, P(P(R("주관사 · KYOBO SECURITIES",f=EFONT,s=8.5,c=RGBColor(0x9F,0xB8,0xDE)))), align=PP_ALIGN.RIGHT)
    # doc badge
    rect(s,22,70,70,9, fill=WHITE, rounded=True)
    txt(s,22,70,70,9, P(P(R(doc_label,f=EFONT,s=11,b=True,c=ACCENT))), align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    paras=[P(R(t,f=KFONT,s=30,b=True,c=WHITE)) for t in title_lines]
    txt(s,22,86,255,40, paras, line_sp=1.1)
    txt(s,22,130,255,12, P(P(R(subtitle,f=KFONT,s=13,c=RGBColor(0xCF,0xE0,0xF5)))), line_sp=1.3)
    # chips
    cx=22
    for c in chips:
        wmm=8+len(c)*2.6
        rect(s,cx,150,wmm,8, fill=RGBColor(0x14,0x3A,0x66), line=RGBColor(0x2E,0x52,0x82), rounded=True)
        txt(s,cx,150,wmm,8, P(P(R(c,f=KFONT,s=9.5,c=WHITE))), align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        cx+=wmm+4
    txt(s,22,PH-22,255,6, P(P(R("STRICTLY PRIVATE & CONFIDENTIAL  ·  2026.06  ·  Prepared by 교보증권",f=EFONT,s=8.5,c=RGBColor(0x9F,0xB8,0xDE)))))
    return s

def divider(prs, no, kr, en):
    s=blank(prs)
    rect(s,0,0,PW,PH, fill=NAVY)
    rect(s,0,0,3.2,PH, fill=INO)
    txt(s,28,82,60,30, P(P(R(no,f=EFONT,s=44,b=True,c=INO))))
    txt(s,28,108,240,16, P(P(R(kr,f=KFONT,s=26,b=True,c=WHITE))))
    txt(s,28,128,240,8, P(P(R(en,f=EFONT,s=12,c=RGBColor(0x9F,0xB8,0xDE)))))
    rect(s,28,124,40,1.0, fill=ACCENT)
    txt(s,PW-22-90,PH-16,90,6, P(P(R("이노시뮬레이션 × 교보증권",f=KFONT,s=9,c=RGBColor(0x9F,0xB8,0xDE)))), align=PP_ALIGN.RIGHT)
    return s

def content(prs, kicker, title, total_holder):
    s=blank(prs); sec_head(s, kicker, title); return s
