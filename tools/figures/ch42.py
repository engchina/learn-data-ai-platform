"""第42章の図"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig, RED  # noqa: E402

f = Fig(1000, 560)
T, W = 560, 61                                   # 予測の時点の x、1 週の幅
f.text(T, 32, "予測の時点（as_of の 0 時）", 17, True, "middle", "red")
f.arrow((T, 44), (T, 500), color="red", head=False)
f.text(T - 12, 70, "この時点で分かっている", 14.5, anchor="end")
f.text(T + 12, 70, "まだ分からない", 14.5)

f.text(30, 115, "正しい特徴量", 16, True)
f.box(T - 4 * W, 92, 4 * W - 4, 56, "直前の 28 日の販売数", [], "gray", size=16)
f.box(T - W, 156, W - 4, 50, "7 日", [], "gray", size=16)
f.text(T - W - 12, 187, "直前の 7 日の販売数", 14.5, anchor="end")

f.text(30, 262, "答え", 16, True)
f.box(T + 2, 236, W, 50, "7 日", [], "red", size=16)
f.text(T + W + 14, 267, "この間に 1 件でも売れたか", 14.5)

f.text(30, 352, "誤った特徴量", 16, True)
f.box(170, 326, 790, 62, "期間の終わりに数えた販売数（sellers.sold_count など）", ["答えの 7 日と、その後まで数えている"], "white", RED, size=16)

f.arrow((170, 440), (965, 440))
for x, s, a in ((170, "9月1日", "start"), (960, "11月30日", "end")):
    f.text(x, 468, s, 14.5, anchor=a)
f.text(T + 12, 494, "配信の本番では、この線の右の値はどこにもない", 14.5, color="red")
f.save("ch42/01_point-in-time")
