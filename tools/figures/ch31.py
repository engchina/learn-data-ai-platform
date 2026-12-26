"""第31章の図"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig  # noqa: E402

f = Fig(1000, 560)
f.box(30, 30, 250, 96, "StreamPipeline", "人が書く、あるべき状態", "gray", sub=15.5)
f.box(375, 170, 250, 90, "比べる", "宣言といまは、同じか", "red", sub=15.5)
f.box(375, 330, 250, 90, "直す", "違う所だけを、宣言どおりに", "white", sub=15.5)
f.box(375, 30, 250, 90, "見る", "宣言と、作った物のいま", "white", sub=15.5)
f.box(700, 20, 285, 340, "作った物", [], "white", top=True)
f.box(718, 70, 250, 76, "KafkaTopic", "→ Strimzi が、トピックを作る", "gray", sub=14.5)
f.box(718, 170, 250, 76, "ConfigMap", "接続の設定を足した SQL", "gray", sub=14.5)
f.box(718, 268, 250, 76, "FlinkDeployment", "→ Flink のオペレーターが動かす", "gray", sub=14.5)
f.arrow((280, 75), (373, 75)); f.arrow((500, 120), (500, 168)); f.arrow((500, 260), (500, 328), color="red")
f.text(512, 300, "違う", 15, True)
f.arrow((625, 385), (842, 385), (842, 362), color="red")
f.arrow((698, 75), (627, 75), dash=True)
f.text(30, 210, "変わるたびに、また見る", 16, True)
f.text(30, 236, "・宣言が変わった", 15); f.text(30, 260, "・作った物が、変わった、消えた", 15); f.text(30, 284, "・前の回が、失敗した", 15)
f.box(30, 460, 940, 70, "データの通り道：clicks → Flink のジョブ → clicks-by-listing", "オペレーターは、この道の外にいる。止まっても、データは流れる", "white", sub=15.5)
f.save("ch31/01_reconcile")
