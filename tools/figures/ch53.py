"""第53章の図"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig

f = Fig(1000, 470)
cols = [("毎晩の控えを置く", "gray"), ("後から写す", "red"), ("両方に書くまで待つ", "gray")]
rows = [("失う量（5 秒分まで）", ["最大 1 日分　×", "数秒分　○", "0　○"]),
        ("また受けるまで（15 分）", ["半日から　×", "15 分　○（訓練で確かめる）", "数分　○"]),
        ("ふだんの速さ", ["変わらない　○", "変わらない　○", "往復の分、遅くなる　△"]),
        ("毎月の費用", ["置き場所だけ", "拠点 B の設備と回線", "三つ目の拠点も要る"]),
        ("増える仕事", ["戻す練習", "遅れの見張り、切替えの訓練", "三拠点の運用"])]
for i, (name, fill) in enumerate(cols):
    f.box(215 + i * 258, 20, 250, 56, name, fill=fill, size=17)
for r, (label, cells) in enumerate(rows):
    y = 86 + r * 62
    f.text(205, y + 33, label, 15, True, "end")
    for i, cell in enumerate(cells):
        bad = cell.endswith("×")
        f.box(215 + i * 258, y, 250, 54, "", cell, fill="red" if i == 1 else "white", sub=15)
f.text(500, 432, "一つ目は、失う量の条件に合わない。三つ目は、要らない条件のために、ふだんの速さと費用を払う", 15.5, True, "middle")
f.save("ch53/01_options")
