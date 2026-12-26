"""第40章の図"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig  # noqa: E402

f = Fig(1000, 470)
f.box(20, 200, 150, 70, "新しいデータ", ["一日分の注文"], "gray", sub=14)
f.box(260, 200, 190, 70, "枝 audit_orders", ["読む人には見えない"], sub=14)
f.box(540, 200, 170, 70, "検査", ["満たさない行を数える"], sub=14)
f.box(800, 60, 180, 70, "枝 main", ["読む人が見る"], "red", sub=14)
f.box(800, 340, 180, 70, "公開しない", ["枝を残して調べる"], "gray", sub=14)
f.arrow((170, 235), (256, 235))
f.text(213, 222, "書く", 14, False, "middle")
f.arrow((450, 235), (536, 235))
f.text(493, 222, "読む", 14, False, "middle")
f.arrow((710, 220), (755, 220), (755, 95), (796, 95))
f.text(745, 160, "0 行なら公開", 14, False, "end")
f.arrow((710, 250), (755, 250), (755, 375), (796, 375), color="#8a7f7a")
f.text(745, 325, "1 行でもあれば", 14, False, "end")
f.arrow((800, 80), (355, 80), (355, 196), color="#8a7f7a")
f.text(575, 68, "枝は、いまの main から作る", 14, False, "middle")
f.text(355, 300, "データのファイルは、ここで一度だけ書く", 14, False, "middle")
f.text(355, 322, "公開は、main の指す先を替えるだけ", 14, False, "middle")
f.save("ch40/01_write-audit-publish")
