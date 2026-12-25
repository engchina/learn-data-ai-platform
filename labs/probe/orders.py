"""正解の分かる注文を JSON で標準出力へ、正解を標準エラーへ書く。  python3 orders.py 開始番号 件数"""
import json
import random
import sys

start, n = int(sys.argv[1]), int(sys.argv[2])
rnd = random.Random(20261225 + start)
total, status = 0, {}
for i in range(start, start + n):
    amount, st = rnd.randrange(300, 50001), rnd.choice(["paid", "paid", "paid", "cancelled"])
    total += amount
    status[st] = status.get(st, 0) + 1
    print(json.dumps({"order_id": i, "seller_id": rnd.randrange(1, 501), "amount": amount, "status": st,
                      "item": "しおさい", "event_time": f"2026-12-25 {i // 3600 % 24:02}:{i // 60 % 60:02}:{i % 60:02}"},
                     ensure_ascii=False))
print(json.dumps({"rows": n, "amount": total, **dict(sorted(status.items()))}), file=sys.stderr)
