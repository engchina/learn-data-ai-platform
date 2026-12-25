"""第37章の図"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig  # noqa: E402

f = Fig(1000, 540)
for y, name, sub in ((85, "人が書く", ""), (260, "道具が作る", "ds.sh"), (445, "基盤が動かす", "")):
    f.text(20, y, name, 16, True)
    if sub:
        f.text(20, y + 24, sub, 14.5)
f.box(140, 20, 400, 110, "仕様 DatasetSpec（specs/）", ["何を、どの条件で、どの軸で集めるか", "担当と説明"], "red")
f.box(580, 20, 400, 110, "元の表の一覧（sources.yaml）", ["使ってよい表、列、型", "一行ずつ違う列"], "gray")
f.box(140, 200, 250, 120, "検査", ["知らない項目や列がないか", "結合で行が増えないか", "日付の区分があるか"])
f.box(435, 200, 250, 120, "計画", ["datasets.json", "表を作る SQL、集計の SQL、", "入れ替える区分"])
f.box(730, 200, 250, 120, "DAG", ["datasets.py", "データセットごとのタスク、", "元が先に終わる順番"])
f.box(140, 400, 250, 110, "Airflow", ["日付か期間を渡し、", "順番に動かす"], "gray")
f.box(435, 400, 250, 110, "Spark（dataset.py）", ["どの仕様にも、", "同じプログラムを使う"], "gray")
f.box(730, 400, 250, 110, "Iceberg の表", ["mart.<仕様の名前>"], "gray")
f.arrow((230, 130), (230, 196))
f.arrow((780, 130), (780, 162), (330, 162), (330, 196))
f.arrow((390, 260), (431, 260))
f.arrow((685, 260), (726, 260))
f.arrow((855, 320), (855, 360), (265, 360), (265, 396))
f.arrow((560, 320), (560, 396))
f.arrow((390, 455), (431, 455))
f.arrow((685, 455), (726, 455))
f.save("ch37/01_spec-to-pipeline")
