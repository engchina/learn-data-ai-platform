"""データセットと指標の仕様を扱う道具

    labs/dataspec/ds.sh check [ファイル…]        仕様を検査する。ファイルを足すと、それも一緒に見る
    labs/dataspec/ds.sh sql <データセット>       生成する SQL を見る
    labs/dataspec/ds.sh source <元の表>          元の表の名前、列、検査を、JSON で出す
    labs/dataspec/ds.sh build [--to 名前空間] [--share] [--bundle] [--audit] [--lineage]
                                                 Airflow の DAG と、Spark に渡す計画を作る。--share は、重なりをまとめる
                                                 --bundle は、元と同じジョブで続けて作る
                                                 --audit は、検査に合格したときだけ公開する。--lineage は、表の関係を知らせる
    labs/dataspec/ds.sh graph                    元の表から何段目かと、どれを使うか
    labs/dataspec/ds.sh overlap                  重なっている計算
    labs/dataspec/ds.sh plan                     重なりをまとめる計画
    labs/dataspec/ds.sh metrics [ファイル…]      指標の仕様を検査し、値の出どころを見る
    labs/dataspec/ds.sh metric <指標> [軸,…]     指標を計算する SQL を見る
    labs/dataspec/ds.sh test                     単体テスト
"""
import json
import sys
from dataclasses import asdict
from pathlib import Path

from . import build, graph, metric, model, sql


def good(extra=(), space="mart"):
    """仕様を読む。誤りがあれば、並べて止まる"""
    specs, wrong = model.load(extra=extra)
    tables, more = model.shapes(specs, space)
    refuse(wrong | more)
    return specs, tables


def refuse(wrong):
    """誤りがあれば、並べて止まる"""
    for name, problems in wrong.items():
        print(f"NG  {name}", *("    " + p for p in problems), sep="\n")
    if wrong:
        sys.exit(1)


def option(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


command, *rest = sys.argv[1:] or [""]
if command == "check":
    specs, _ = good([Path(f) for f in rest])
    print(f"OK  仕様 {len(specs)} 本")
elif command == "sql":
    specs, tables = good()
    print(sql.create(specs[rest[0]], tables) + ";\n\n" + sql.select(specs[rest[0]], tables))
elif command == "source":
    print(json.dumps(asdict(model.sources()[rest[0]]), ensure_ascii=False))
elif command == "build":
    space = option("--to", "mart")
    specs, tables = good(space=space)
    if "--share" in rest:
        _, specs = graph.share(specs, tables, model.shapes)
        tables, _ = model.shapes(specs, space)
    build.write(specs, tables, space, *(f"--{o}" in rest for o in ("bundle", "audit", "lineage")))
elif command == "graph":
    specs, _ = good([Path(f) for f in rest])
    for name in model.ordered(specs):
        print(f"{len(graph.path(name, specs))} 段目  {name} ← {'、'.join(specs[name].inputs)}")
elif command == "overlap":
    same, within, alike = graph.overlaps(*good())
    print(*(f"同じ計算　　　{'、'.join(g)}" for g in same), sep="\n")
    print(*(f"含まれる計算　{a} は {b} から作れる" for a, b in sorted(within.items())), sep="\n")
    print(*(f"条件と軸が同じ　{'、'.join(g)}" for g in alike), sep="\n")
elif command == "plan":
    specs, tables = good()
    steps, new = graph.share(specs, tables, model.shapes)
    for what, name, onto in steps:
        print(f"{what}：{name} ← {onto}" + (f"（いまは {'、'.join(specs[name].inputs)}）" if name in specs else ""))
    after, _ = model.shapes(new)
    same = all(graph.meaning(n, specs, tables)[0] == graph.meaning(n, new, after)[0] for n in specs)
    print("計算の中身：" + ("すべて前と同じ" if same else "変わったものがあります"))
    for title, s in (("前", specs), ("後", new)):
        print(f"{title}：データセット {len(s)}、元の表を読む回数 " + "、".join(f"{t} {n}" for t, n in graph.scans(s, tables).items()))
elif command in ("metrics", "metric"):
    specs, tables = good()
    metrics, wrong = metric.load(extra=[Path(f) for f in rest] if command == "metrics" else ())
    refuse(wrong | metric.check(metrics, specs, tables))
    if command == "metrics":
        for name, m in metrics.items():
            print(f"{name}（{m.label}、{m.owner}）：{metric.provider(m, specs, tables)} から、{'・'.join(m.axes)} で分けられる")
    else:
        by = rest[1].split(",") if rest[1:] else []
        print(metric.sql_from(metrics[rest[0]], by, specs, tables)[1])
else:
    sys.exit(__doc__)
