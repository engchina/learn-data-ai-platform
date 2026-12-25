"""第24章の図"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig  # noqa: E402

f = Fig(1000, 520)
f.box(40, 40, 410, 300, "拠点 A（shiosai-a）", [], "gray", top=True)
f.box(550, 40, 410, 300, "拠点 B（shiosai-b）", [], "gray", top=True)
f.box(80, 95, 330, 130, "Kafka", ["clicks、orders-events、_schemas", "どこまで読んだか"])
f.box(590, 95, 330, 130, "Kafka", ["同じ名前のトピック", "B の番号に直した「どこまで読んだか」"])
f.box(590, 262, 260, 58, "MirrorMaker 2", ["A から読み、B へ書く"], size=16, sub=14)
f.arrow((410, 200), (500, 200), (500, 291), (588, 291), label="読む", at=(500, 190))
f.arrow((720, 260), (720, 228), label="書く", at=(755, 249))
f.box(80, 420, 330, 66, "送る係・受け取る係", ["ふだんは A"], size=16, sub=14)
f.box(590, 420, 330, 66, "送る係・受け取る係", ["A が止まったら B"], "red", size=16, sub=14)
f.arrow((245, 418), (245, 228))
f.arrow((412, 453), (588, 453), color="red", dash=True, label="切り替える", at=(500, 442))
f.arrow((885, 418), (885, 228), color="red", dash=True)
f.save("ch24/01_two-sites")
