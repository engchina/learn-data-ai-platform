"""自作の図（SVG）を描くための小さな道具。色・文字・矢印の形を全章でそろえる。

    from figure import *            # tools/ を PYTHONPATH に入れる
    f = Fig(1000, 400); f.card(...); f.line([...]); f.save("ch05/01_replicated-log.svg")
"""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1] / "images"
RED,INK,LINE="#C74634","#2b2b2b","#8a7f7a"
PALE,WARM,GREY,BLUE="#fbeeea","#f7f3f1","#ffffff","#eaf1f7"
class Fig:
    def __init__(s,w,h):
        s.w,s.h,s.o=w,h,[]
    def box(s,x,y,w,h,fill=GREY,stroke=LINE,sw=1.5,rx=8,dash=""):
        s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"'+(f' stroke-dasharray="{dash}"' if dash else "")+'/>')
    def t(s,x,y,text,size=18,bold=False,anchor="start",fill=INK,mono=False):
        s.o.append(f'<text x="{x}" y="{y}" font-size="{size}"'+(' font-weight="bold"' if bold else "")+(f' text-anchor="{anchor}"' if anchor!="start" else "")+(f' fill="{fill}"' if fill!=INK else "")+(' font-family="\'DejaVu Sans Mono\',\'Noto Sans Mono CJK JP\',monospace"' if mono else "")+f'>{text}</text>')
    def card(s,x,y,w,h,title,lines=(),fill=GREY,stroke=LINE,size=18,small=15,lh=22,sw=1.5,mono=False):
        s.box(x,y,w,h,fill,stroke,sw)
        n=len(lines); block=size+(n*lh+4 if n else 0); top=y+(h-block)/2+size*0.88
        s.t(x+w/2,round(top,1),title,size,True,"middle",mono=mono)
        for i,l in enumerate(lines): s.t(x+w/2,round(top+6+(i+1)*lh,1),l,small,anchor="middle")
    def line(s,pts,color=INK,sw=2.2,dash="",head=True):
        d="M"+" L".join(f"{a},{b}" for a,b in pts)
        s.o.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}"'+(f' stroke-dasharray="{dash}"' if dash else "")+(f' marker-end="url(#{"r" if color==RED else "k"})"' if head else "")+'/>')
    def save(s,name):
        m="".join(f'<marker id="{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for i,c in (("k",INK),("r",RED)))
        p=ROOT/name; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" font-family="\'Noto Sans CJK JP\',\'Noto Sans JP\',\'Yu Gothic\',sans-serif" fill="{INK}">\n  <defs>{m}</defs>\n  <rect width="{s.w}" height="{s.h}" fill="#fff"/>\n  '+"\n  ".join(s.o)+"\n</svg>\n",encoding="utf-8")
