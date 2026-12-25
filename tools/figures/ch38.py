"""第38章の図"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig  # noqa: E402

f = Fig(1000, 640)
f.text(480, 30, "元の表から作るもの", 16, True, "middle")
f.text(850, 30, "ほかのデータセットから作るもの", 16, True, "middle")
FIRST = [("daily_sales", "red", "同じ計算 A"), ("keiri_sales_by_day", "red", "同じ計算 A"), ("seller_daily_sales", "red", "同じ計算 B"),
         ("shop_revenue", "red", "同じ計算 B"), ("daily_item_sales", "white", "B に含まれる"), ("seller_monthly_sales", "white", "B に含まれる"),
         ("category_daily_sales", "white", "条件と軸が同じ C"), ("daily_gmv", "white", "条件と軸が同じ C")]
Y = {}
for i, (name, fill, note) in enumerate(FIRST):
    Y[name] = 50 + i * 73
    f.box(350, Y[name], 260, 58, name, [note], fill, size=16, sub=14)
f.box(20, 230, 180, 70, "orders", ["元の表"], "gray", sub=14)
f.box(20, 540, 180, 60, "listings", ["元の表"], "gray", sub=14)
f.box(765, 60, 180, 60, "sellers", ["元の表"], "gray", sub=14)
for name, y in Y.items():
    f.arrow((200, 265), (270, 265), (270, y + 22), (346, y + 22))
for name in ("category_daily_sales", "daily_gmv"):
    f.arrow((200, 570), (300, 570), (300, Y[name] + 42), (346, Y[name] + 42), color="#8a7f7a")
for name, base in (("top_sellers", "seller_daily_sales"), ("category_monthly_sales", "category_daily_sales"), ("finance_report", "daily_gmv")):
    f.box(730, Y[base], 250, 58, name, [], size=16)
    f.arrow((610, Y[base] + 29), (726, Y[base] + 29))
f.arrow((855, 120), (855, Y["seller_daily_sales"] - 4), color="#8a7f7a")
f.save("ch38/01_flow-graph")
