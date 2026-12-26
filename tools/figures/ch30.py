"""第30章の図"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig  # noqa: E402

rows = [
    ("数字の古さ", "8.1 秒", "6.4 秒", "2.4 秒（レイク側 47.8 秒）"),
    ("数えて返るまで", "1.9 秒", "2.3 秒", "2.7 秒（レイク側 0.9 秒）"),
    ("1 件を引く", "1.0 秒", "1.3 秒", "0.6 秒"),
    ("順番が逆に届いた変化", "先に Flink で選ぶ", "表の設定で選ぶ", "表の設定で選ぶ"),
    ("ファイルのまとめ", "別に動かす（第14章）", "書くジョブが行う", "サーバーが行う"),
    ("増える物", "なし", "書き手と読み手の部品", "サーバー 3 種と、移すジョブ"),
    ("いまの道具で読む", "そのまま読める", "部品を足す", "レイク側は、そのまま読める"),
]
x, w = [30, 250, 480, 710], [210, 220, 220, 260]
f = Fig(1000, 560)
for i, name in enumerate(["Iceberg", "Paimon", "Fluss"], 1):
    f.box(x[i], 20, w[i], 46, name, [], "gray", size=18)
y = 84
for n, row in enumerate(rows):
    for i, cell in enumerate(row):
        if i:
            best = (n, i) in {(0, 3), (2, 3), (3, 2), (3, 3), (5, 1), (6, 1)}
            f.box(x[i], y, w[i], 44, cell, [], "red" if best else "white", size=15)
        else:
            f.text(x[0], y + 28, cell, 15.5, True)
    y += 52
f.text(x[0], y + 34, "向く用途", 15.5, True)
for i, (a, b) in enumerate([("ほかの表とつなぐ", "数秒の遅れでよい"), ("更新が多く", "自動でまとめたい"), ("書いてすぐ引きたい", "流れとして読みたい")], 1):
    f.box(x[i], y + 4, w[i], 74, a, b, "gray", size=15.5, sub=15)
f.save("ch30/01_comparison")
