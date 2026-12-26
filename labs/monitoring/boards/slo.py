"""「流通総額の画面の SLO」：約束を守れているか、許容量はあとどれだけか（第50章）"""
SEEN = 'sum(increase(shiosai_order_visible_seconds_bucket{le="5.0"}[%s]))'
ALL = "sum(increase(shiosai_orders_total[%s]))"
OK, CHECKS = 'sum(increase(shiosai_gmv_checks_total{result="ok"}[%s]))', "sum(increase(shiosai_gmv_checks_total[%s]))"


def left(good, total, allowed):
    """30 日の許容量の残り。0 を下回ったら、使い切っている"""
    return f"1 - clamp_min(1 - ({good % '30d'}) / ({total % '30d'}), 0) / {allowed}"


STEPS = [(None, "red"), (0.0001, "orange"), (0.5, "green")]
BOARD = board("slo", "流通総額の画面の SLO", [
    ("1. あと、どれだけ失敗してよいか（30 日の許容量の残り）", [
        ("stat", "新しさ：99% の注文が、5 秒以内に入る", 12, "percentunit", STEPS, [(left(SEEN, ALL, 0.01), "残り")]),
        ("stat", "正しさ：照合の 99.9% で、金額が合う", 12, "percentunit", STEPS, [(left(OK, CHECKS, 0.001), "残り")])]),
    ("2. どれくらいの速さで使っているか（1 なら、30 日でちょうど使い切る）", [
        ("graph", "新しさ", 12, "none", [(None, "green"), (14.4, "red")], [('slo:burn:5m{slo="freshness"}', "5 分"), ('slo:burn:1h{slo="freshness"}', "1 時間"), ('slo:burn:6h{slo="freshness"}', "6 時間")]),
        ("graph", "正しさ", 12, "none", [(None, "green"), (14.4, "red")], [('slo:burn:5m{slo="correctness"}', "5 分"), ('slo:burn:1h{slo="correctness"}', "1 時間"), ('slo:burn:6h{slo="correctness"}', "6 時間")])]),
    ("3. いま、何が起きているか", [
        ("graph", "1 秒の注文の数", 12, "none", None, [("sum(rate(shiosai_orders_total[1m]))", "受け付けた"), ("sum(rate(shiosai_order_visible_seconds_count[1m]))", "画面に入った")]),
        ("graph", "画面の金額 − 受け付けた金額", 12, "locale", None, [("max(shiosai_gmv_drift)", "差（円）")])]),
])
for panel in BOARD["panels"]:
    if panel["title"] in ("新しさ", "正しさ"):
        panel["fieldConfig"]["defaults"]["custom"]["thresholdsStyle"] = {"mode": "dashed"}
    if panel["type"] == "stat":
        panel["fieldConfig"]["defaults"].pop("min")
    if panel["title"].startswith("画面の金額"):
        panel["fieldConfig"]["defaults"].pop("min")
