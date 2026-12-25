"""自作の図（SVG）を、同じ見た目で描くための小さな部品。図の中身は tools/figures/chNN.py に書く。

    python3 tools/figures/ch13.py        # images/ch13/ の SVG を描き直す
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INK, RED, LINE, SOFT = "#2b2b2b", "#C74634", "#8a7f7a", "#d8c6c0"
FILL = {"white": "#ffffff", "gray": "#f7f3f1", "red": "#fbeeea"}


def width(text, size):
    return sum(size if ord(c) > 0x2E7F else size * 0.56 for c in text)


class Fig:
    def __init__(self, w=1000, h=600):
        self.w, self.h, self.out = w, h, []

    def text(self, x, y, s, size=15, bold=False, anchor="start", color=INK):
        """color に red と書くと強調の色"""
        color = RED if color == "red" else color
        weight = ' font-weight="bold"' if bold else ""
        self.out.append(f'<text x="{x}" y="{y}" font-size="{size}"{weight} text-anchor="{anchor}" fill="{color}">{escape(s)}</text>')

    def box(self, x, y, w, h, title="", lines=(), fill="white", stroke=None, size=18, sub=15, top=False):
        """角の丸い四角。title は太字、lines は下の行。top=True なら上に寄せる"""
        stroke = stroke or (RED if fill == "red" else LINE)
        self.out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{FILL[fill]}" stroke="{stroke}" stroke-width="1.6"/>')
        lines = [lines] if isinstance(lines, str) else list(lines)
        rows = ([(title, size, True)] if title else []) + [(s, sub, False) for s in lines]
        total = sum(z * 1.5 for _, z, _ in rows)
        cy = y + 8 if top else y + (h - total) / 2
        for s, z, bold in rows:
            assert width(s, z) <= w - 10, f"文字がはみ出す: {s}"
            cy += z * 1.5
            self.text(x + w / 2, round(cy - z * 0.42, 1), s, z, bold, "middle")

    def arrow(self, *points, color=INK, dash=False, label="", at=None, size=14.5, anchor="middle", head=True):
        """点を順に結ぶ矢印。label は at の位置（省くと真ん中の上）に書く"""
        key, color = ("r", RED) if color == "red" else ("k", color)
        d = "M" + " L".join(f"{x},{y}" for x, y in points)
        self.out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2.2"' + (' stroke-dasharray="7 5"' if dash else "")
                        + (f' marker-end="url(#{key})"' if head else "") + "/>")
        if label:
            (x1, y1), (x2, y2) = points[0], points[-1]
            x, y = at or ((x1 + x2) / 2, (y1 + y2) / 2 - 8)
            for i, s in enumerate(label.split("\n")):
                self.text(x, y + i * size * 1.45, s, size, anchor=anchor, color=color)

    def save(self, name):
        marker = "".join(f'<marker id="{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
                         f'<path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for k, c in (("k", INK), ("r", RED)))
        path = ROOT / "images" / f"{name}.svg"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
                        "font-family=\"'Noto Sans CJK JP','Noto Sans JP','Yu Gothic',sans-serif\" fill=\"" + INK + '">\n'
                        f'  <defs>{marker}</defs>\n  <rect width="{self.w}" height="{self.h}" fill="#fff"/>\n  '
                        + "\n  ".join(self.out) + "\n</svg>\n", encoding="utf-8")
        print("描きました:", path.relative_to(ROOT))
