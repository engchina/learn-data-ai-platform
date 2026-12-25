"""第19章の図"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig  # noqa: E402

f = Fig(1000, 620)
f.text(30, 40, "直す人", 17, bold=True)
f.box(230, 20, 250, 80, "あなた", ["YAML で宣言する"], "white")
f.box(620, 20, 350, 80, "オペレーター（Strimzi）", ["宣言と、いまの姿を合わせる"], "gray")
f.arrow((480, 60), (616, 60), label="Kafka、KafkaTopic", at=(548, 46), size=13.5)
f.text(30, 190, "制御の面", 17, bold=True)
for i in range(3):
    f.box(230 + i * 250, 160, 230, 70, f"コントローラー {i + 1}", ["いまの責任者" if i == 0 else "写しを持つ"], "gray", size=16, sub=14)
f.arrow((790, 100), (790, 156), dash=True)
f.text(30, 380, "データの面", 17, bold=True)
for i in range(3):
    x = 230 + i * 250
    f.box(x, 330, 230, 130, f"ブローカー（zone-{i + 1}）", ["パーティション 0", "リーダー" if i == 0 else "複製"], "red" if i == 0 else "white", size=16, sub=14)
    f.arrow((345, 230), (345, 275), (x + 115, 275), (x + 115, 326), dash=True) if i else f.arrow((345, 230), (345, 326), dash=True)
f.text(600, 262, "だれがリーダーかを知らせる", 14.5, anchor="middle")
f.arrow((464, 415), (476, 415), color="red")
f.arrow((345, 460), (345, 482), (845, 482), (845, 464), color="red")
f.text(600, 502, "複製へ写す", 14.5, anchor="middle", color="red")
f.box(60, 545, 230, 60, "送る係", (), "white", size=16)
f.box(400, 545, 230, 60, "読む係", (), "white", size=16)
f.arrow((200, 545), (200, 440), (226, 440), color="red")
f.arrow((290, 460), (290, 525), (515, 525), (515, 541), color="red")
f.save("ch19/01_planes")
