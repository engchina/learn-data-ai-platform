"""第45章の図。値は、verification/logs/sh-ch45.json の batching の結果から取る"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig, RED, ROOT, SOFT  # noqa: E402

GRAY = "#6b6460"
log = json.dumps(json.loads((ROOT / "verification/logs/sh-ch45.json").read_text())["steps"]["batching"], ensure_ascii=False)
rows = {}
for name, users, rate, half, slow in re.findall(r"(large-[\w-]+) +1 +(\d+) +([\d,]+) +([\d.]+) ms +([\d.]+) ms", log):
    rows[name, int(users)] = float(rate.replace(",", "")), float(half), float(slow)
assert len(rows) == 16, len(rows)

f = Fig(1000, 520)
panels = [("同時 64：1 秒に答えた回数", lambda r: r[64][0], "{:,.0f}", 18000), ("同時 64：99% の遅延（ミリ秒）", lambda r: r[64][2], "{:.0f}", 56),
          ("同時 1：半分の遅延（ミリ秒）", lambda r: r[1][1], "{:.1f}", 6.6)]
kinds = [("", "まとめない"), ("-wait0", "まとめる（待たない）"), ("-wait500", "0.5 ミリ秒まで待つ"), ("-wait2000", "2 ミリ秒まで待つ")]
for p, (title, pick, form, top) in enumerate(panels):
    left, wide = 218 + p * 262, 178
    f.text(left, 34, title, 14.5, True)
    for g, (base, engine) in enumerate((("large-cpu4", "CPU"), ("large-trt", "GPU（TensorRT）"))):
        y0 = 70 + g * 222
        if p == 0:
            f.text(20, y0 + 8, engine, 16, True)
        f.out.append(f'<line x1="{left}" y1="{y0 + 20}" x2="{left}" y2="{y0 + 196}" stroke="{SOFT}" stroke-width="1.4"/>')
        for i, (suffix, label) in enumerate(kinds):
            y = y0 + 28 + i * 42
            if p == 0:
                f.text(left - 12, y + 18, label, 14.5, anchor="end")
            v = pick({c: rows[base + suffix, c] for c in (1, 64)})
            w = round(wide * v / top, 1)
            f.out.append(f'<path d="M{left},{y} h{w - 4} q4,0 4,4 v16 q0,4 -4,4 h-{w - 4} z" fill="{RED if suffix == "-wait0" else GRAY}"/>')
            f.text(left + w + 8, y + 18, form.format(v), 14.5, suffix == "-wait0")
f.save("ch45/01_batching")
