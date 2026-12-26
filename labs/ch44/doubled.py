"""第44章：同じ行が二回入った学習データを作る。集計のやり直しで、よく起きる"""
from pathlib import Path

import duckdb

here = Path.home() / "shiosai-ml/features"
duckdb.sql(f"""COPY (
    SELECT * FROM '{here}/training.parquet' UNION ALL
    (SELECT * FROM '{here}/training.parquet' ORDER BY as_of DESC, listing_id LIMIT 500)
) TO '{here}/doubled.parquet' (FORMAT parquet)""")
print("doubled.parquet を作りました。500 行が、二回入っています")
