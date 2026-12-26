"""第49章の図"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig  # noqa: E402

f = Fig(1000, 560)
f.text(30, 40, "注文の道", 17, True)
xs = [30, 235, 440, 645, 825]
for x, w, t, s, c in [(30, 140, "shop", "受付", "white"), (235, 150, "orders-live", "Kafka", "gray"), (450, 130, "gmv-live", "Flink", "white"),
                      (645, 130, "gmv-live", "Kafka", "gray"), (840, 130, "gmv-view", "表示", "white")]:
    f.box(x, 60, w, 80, t, s, c, sub=15)
for a, b in [(170, 233), (385, 448), (580, 643), (775, 838)]:
    f.arrow((a, 100), (b, 100))
f.text(308, 170, "ヘッダー traceparent で、トレースの番号を渡す", 15.5, True, "middle", color="#c0392b")
f.text(116, 235, "観測の道", 17, True)
for x in (100, 515, 905):
    f.arrow((x, 140), (x, 248), dash=True)
f.box(30, 250, 940, 80, "otel-collector", "受け取り、まとめ、分ける。トレースから、回数と時間の指標も作る", "red", sub=15.5)
for x, t, s in [(30, "Tempo", "トレース"), (365, "Prometheus", "指標。例に、トレースの番号を付ける"), (700, "Loki", "ログ。トレースの番号を付ける")]:
    f.box(x, 385, 270, 76, t, s, "gray", sub=14.5)
    f.arrow((x + 135, 330), (x + 135, 383))
f.box(30, 500, 940, 44, "Grafana「注文の道筋」：指標の点 → トレース → 同じ番号のログ", [], "white", size=16.5)
for x in (165, 500, 835):
    f.arrow((x, 461), (x, 498))
f.save("ch49/01_telemetry")
