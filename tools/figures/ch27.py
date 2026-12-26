"""第27章の図"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig  # noqa: E402

f = Fig(1000, 600)
f.box(40, 30, 920, 170, "メモリー（Flink が割り当てた管理メモリーの中）", [], "gray", size=17, top=True)
f.box(80, 80, 380, 96, "書き込みの表（MemTable）", ["新しい値を、キーの順に並べてためる", "いっぱいになると、まとめて書き出す"], size=17, sub=14.5)
f.box(560, 80, 360, 96, "ブロックキャッシュ", ["ディスクから読んだものを、しばらく置く", "ここにあれば、ディスクを読まない"], size=17, sub=14.5)
f.box(40, 260, 920, 310, "TaskManager の手元のディスク（SST ファイル。書いた後は、変えない）", [], "gray", size=17, top=True)
for i in range(4):
    f.box(80 + i * 92, 320, 80, 44, "SST", size=15)
f.text(470, 347, "L0：書き出したまま。範囲が重なる", 15.5)
for i in range(6):
    f.box(80 + i * 92, 410, 80, 44, "SST", size=15)
f.text(650, 437, "L1：重なりを除き、並べ直した", 15.5)
for i in range(9):
    f.box(80 + i * 92, 500, 80, 44, "SST", size=15)
f.text(500, 562, "L2 から先：より大きく、より古い", 15.5, anchor="middle")
f.arrow((120, 178), (120, 318), label="書き出し（flush）", at=(132, 236), anchor="start")
f.arrow((260, 366), (260, 408), color="red"); f.arrow((260, 456), (260, 498), color="red")
f.text(272, 393, "圧縮（compaction）：古い値を捨てて、下へまとめ直す", 15, color="red")
f.arrow((880, 318), (880, 178), dash=True, label="読む", at=(868, 236), anchor="end")
f.save("ch27/01_lsm")
