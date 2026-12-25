"""第9章：クリックと出品を三つの方法で結合し、時間と、ノードの間で送った量を比べる

    spark-submit /labs/ch09/joins.py
"""
import statistics

from pyspark.sql import SparkSession

from measure import Measure

SQL = """
    SELECT /*+ {hint}(l) */ l.category, c.type, count(*) AS events
    FROM clicks c JOIN listings l ON c.listing_id = l.listing_id
    GROUP BY l.category, c.type
"""
spark = SparkSession.builder.appName("joins").getOrCreate()
spark.read.parquet("/shiosai/parquet/clicks").createOrReplaceTempView("clicks")
spark.read.parquet("/shiosai/parquet/listings").createOrReplaceTempView("listings")
measure = Measure(spark)
spark.sql(SQL.format(hint="BROADCAST")).collect()  # 最初の 1 回は、準備の時間が入るので捨てる

print(f"{'方法':<12}  時間の中央値  シャッフルした量  配った量")
answers = set()
for hint in ("BROADCAST", "SHUFFLE_HASH", "MERGE"):
    rows = []
    results = [measure.run(hint, lambda: rows.append(spark.sql(SQL.format(hint=hint)).collect())) for _ in range(5)]
    answers |= {tuple(sorted(tuple(r) for r in one)) for one in rows}
    print(f"{hint:<14}{statistics.median(r['seconds'] for r in results):>10.1f} 秒"
          f"{results[-1]['shuffle'] / 1024 ** 2:>14.1f} MB   {results[-1]['broadcast'] or '-'}")
print("三つの結果は", "同じ" if len(answers) == 1 else "違う")
