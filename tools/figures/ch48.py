"""第48章の図"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig  # noqa: E402

f = Fig(1000, 560)
f.text(30, 34, "出品が変わったとき", 18, True)
f.box(30, 52, 190, 84, "出品の側", "変更に番号（版）を付ける", "white", sub=14)
f.box(290, 52, 200, 84, "Kafka", "listings-changes", "gray", sub=14)
f.box(560, 52, 220, 84, "索引のサービス ×3", "古い版を捨て、埋め込む", "red", sub=14)
f.arrow((220, 94), (288, 94)); f.arrow((490, 94), (558, 94))
f.box(560, 214, 410, 92, "PostgreSQL（rag-db）", "出品と規約のベクトル（pgvector）、関係（AGE）", "gray", sub=14)
f.arrow((670, 136), (670, 212), color="red")
f.box(810, 52, 160, 84, "注文、出品者", "まとめて取り込む", "white", sub=14)
f.arrow((890, 136), (890, 212))
f.text(30, 356, "問い合わせが来たとき", 18, True)
f.box(30, 376, 190, 84, "利用者", "問い合わせ", "white", sub=14)
f.box(290, 376, 200, 84, "回答のサービス", "根拠を集め、確かめる", "red", sub=14)
f.box(560, 376, 220, 84, "検索のサービス", "読むだけの権限", "red", sub=14)
f.box(290, 492, 200, 58, "モデル（llama.cpp）", [], "gray", size=15)
f.arrow((220, 418), (288, 418)); f.arrow((490, 418), (558, 418)); f.arrow((670, 376), (670, 308)); f.arrow((390, 460), (390, 490))
f.text(530, 528, "回答のサービスは、データベースのパスワードを持たない", 14.5)
f.save("ch48/01_rag-events")
