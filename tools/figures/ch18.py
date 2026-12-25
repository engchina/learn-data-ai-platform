"""第18章の図"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig  # noqa: E402

f = Fig(1000, 560)
X = [190, 392, 594, 796]
for x, name, step in zip(X, ["① 過去の分を写す", "② 両方へ書く", "③ 読み手を切り替える", "④ 撤去する"], ["Step 2", "Step 3", "Step 3、4", "この章では行わない"]):
    f.box(x, 24, 192, 66, name, [step], "gray", size=17, sub=14)
for y, name in ((130, "古い表"), (220, "新しい表"), (310, "読み手"), (400, "日ごとの照合")):
    f.text(30, y + 38, name, 17, bold=True)
f.box(190, 130, 596, 60, "毎晩の分を書き続ける（いつでも戻せる）", (), "white", size=16)
f.box(796, 130, 192, 60, "書くのをやめる", (), "gray", size=16)
f.box(190, 220, 192, 60, "過去の分", (), "white", size=16)
f.box(392, 220, 596, 60, "過去の分 ＋ 毎晩の分", (), "red", size=16)
f.box(190, 310, 394, 60, "古い表を読む", (), "white", size=16)
f.box(594, 310, 394, 60, "新しい表を読む", (), "red", size=16)
f.box(190, 400, 596, 60, "食い違いが 1 日でもあれば、先へ進まない", (), "white", size=16)
f.arrow((690, 476), (690, 520), (488, 520), (488, 476), color="red", label="切り替えた後に食い違ったら、印を戻して、古い表を読む", at=(589, 546))
f.save("ch18/01_migration")
