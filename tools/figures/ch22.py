"""第22章の図。labs/ch22/results.json（measure.sh の結果）から描く"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig, RED, ROOT, SOFT  # noqa: E402

GRAY = "#6b6460"
results = json.loads((ROOT / "labs/ch22/results.json").read_text())


def series(name):
    """決めた速さと、実際に出た速さ・p99。目標の速さに届かなかった点も、そのまま描く"""
    return sorted((v["mb"], v["p99"]) for k, v in results.items() if k.startswith(name + "|") and not k.endswith("max"))


f = Fig(1000, 520)
L, R, T, B = 110, 860, 50, 440
X = lambda mb: round(L + (R - L) * mb / 100, 1)                                       # noqa: E731
Y = lambda ms: round(B - (B - T) * (math.log10(ms) - math.log10(3)) / (math.log10(3000) - math.log10(3)), 1)  # noqa: E731
f.text(20, 28, "p99 の遅れ（ミリ秒）", 15)
for ms in (10, 100, 1000):
    f.out.append(f'<line x1="{L}" y1="{Y(ms)}" x2="{R}" y2="{Y(ms)}" stroke="{SOFT}" stroke-width="1"/>')
    f.text(L - 12, Y(ms) + 5, f"{ms:,}", 14.5, anchor="end")
f.out.append(f'<line x1="{L}" y1="{B}" x2="{R}" y2="{B}" stroke="{GRAY}" stroke-width="1.4"/>')
for mb in range(0, 101, 20):
    f.text(X(mb), B + 24, str(mb), 14.5, anchor="middle")
f.text((L + R) / 2, B + 56, "送る速さ（MB/秒）", 15, anchor="middle")
f.out.append(f'<line x1="{L}" y1="{Y(50)}" x2="{R}" y2="{Y(50)}" stroke="{GRAY}" stroke-width="1.6" stroke-dasharray="7 5"/>')
f.text(R, Y(50) - 9, "目標：50 ミリ秒", 14.5, anchor="end")
for name, color, label in (("はじめ", GRAY, "はじめの設定"), ("まとめて-zstd", RED, "まとめて zstd")):
    points = series(name)
    f.out.append('<polyline points="' + " ".join(f"{X(a)},{Y(b)}" for a, b in points) + f'" fill="none" stroke="{color}" stroke-width="2.6"/>')
    for a, b in points:
        f.out.append(f'<circle cx="{X(a)}" cy="{Y(b)}" r="5.5" fill="{color}" stroke="#fff" stroke-width="2"/>')
    a, b = points[-1]
    f.text(X(a) + 14, Y(b) + 5, label, 16, True)
f.save("ch22/01_throughput")
