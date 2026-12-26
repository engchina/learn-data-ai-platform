"""第41章の図"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig  # noqa: E402

f = Fig(1000, 560)
X = [(20, 210), (240, 190), (440, 190), (640, 160), (810, 170)]
for (x, w), title, note in zip(X, ["だれが、何のために", "個人", "組み合わせ", "番号・一般", "見える行"],
                               ["利用者と、名乗った目的", "氏名、メール、電話", "生まれた年、登録した日", "地域、注文の番号など", "internal.users"]):
    f.text(x + w / 2, 32, title, 16, True, "middle")
    f.text(x + w / 2, 54, note, 14, False, "middle")
ROWS = [("analyst", "目的は問わない", ["隠す（NULL）", "粗くする", "見せる", "全国"]),
        ("support", "目的なし", ["隠す（NULL）", "粗くする", "見せる", "大阪府と兵庫県"]),
        ("support", "目的 inquiry", ["見せる", "見せる", "見せる", "大阪府と兵庫県"]),
        ("accountant", "目的は問わない", ["断る", "断る", "断る", "なし"])]
FILL = {"見せる": "red", "断る": "gray", "なし": "gray"}
for i, (who, why, cells) in enumerate(ROWS):
    y = 75 + i * 88
    f.box(X[0][0], y, X[0][1], 74, who, [why], "gray", size=16, sub=14)
    for (x, w), cell in zip(X[1:], cells):
        f.box(x, y, w, 74, cell, [], FILL.get(cell, "white"), size=16)
f.text(20, 460, "分類のない列は、だれにも見せない（NULL）。登録のない利用者と、書き込みは、断る。", 15)
f.text(20, 488, "accountant は、mart の表なら読める。mart.top_sellers の name（個人）は、ここでも隠す。", 15)
f.text(20, 516, "粗くする：生まれた年は 10 年ごと、登録した日は年の初めの日にする。", 15)
f.save("ch41/01_policy")
