"""第55章の図。値は、各章と第55章の結果から取る"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig  # noqa: E402

f = Fig(1000, 640)
for x, w, t, s, c in [(20, 130, "受付 ×2", "shop", "white"), (200, 150, "Kafka ×3", "orders-live", "gray"), (400, 150, "Flink", "gmv-live", "white"),
                      (600, 150, "Kafka ×3", "gmv-live", "gray"), (800, 180, "画面", "gmv-view", "white")]:
    f.box(x, 24, w, 76, t, s, c, sub=15)
for a, b in [(150, 198), (350, 398), (550, 598), (750, 798)]:
    f.arrow((a, 62), (b, 62))
rows = [
    ("信頼性", "壊れても、失わないか", [("同じ障害で失敗した注文", "1,723 件 → 23 件", "55"), ("二度数えた注文", "962 件 → 0 件", "55"), ("ノードが止まったときの画面", "3 分以上止まる（残る弱さ）", "55")]),
    ("拡張性", "増えても、耐えるか", [("売出しの想定の 10 倍", "1 秒に 400 件で、失敗 0", "55"), ("それより先", "1 秒に 800 件で、失敗が出る", "55"), ("ブローカーを足す", "止めずに、3 台を 4 台に", "23")]),
    ("性能", "速いか", [("注文の返事の 99%", "42 ミリ秒（1 秒に 400 件）", "55"), ("画面に入るまで", "全部が 0.25 秒以内（1 秒に 400 件）", "55"), ("クリックを送る", "1 秒 40 MB で、99% が 22 ミリ秒", "22")]),
    ("費用", "いくらか", [("ひと月の合計", "およそ 12 万円（仮の単価）", "52"), ("その内訳", "99% が計算", "52"), ("いちばん効く対策", "予約の直しで 4,198 円", "52")])]
for i, (name, question, items) in enumerate(rows):
    y = 132 + i * 124
    f.box(20, y, 190, 108, name, question, "red", sub=15)
    f.box(210, y, 770, 108, "", [], "white")
    for k, (what, value, chapter) in enumerate(items):
        f.text(232, y + 30 + k * 32, what, 15.5)
        f.text(540, y + 30 + k * 32, value, 16, True)
        f.text(962, y + 30 + k * 32, f"第{chapter}章", 14, anchor="end")
f.save("ch55/02_final-map")
