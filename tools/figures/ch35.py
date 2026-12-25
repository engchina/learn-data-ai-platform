"""第35章の図"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig  # noqa: E402

f = Fig(1000, 640)
for y, state, note in ((40, "None", "実行を作った直後"), (190, "scheduled", "選ばれるのを待つ"), (500, "queued", "エグゼキューターへ")):
    f.box(30, y, 190, 80, state, [note], "gray", size=19)
f.arrow((125, 120), (125, 186))
f.arrow((125, 270), (125, 496), color="red")

f.box(290, 30, 680, 100, "insert_mapping → get_weight", ["実行を作るときに重みを計算し、priority_weight に書く", "taskinstance.py:1356、priority_strategy.py:70"])
f.box(290, 165, 680, 90, "_schedule_all_dag_runs → schedule_tis", ["依存がそろったタスクを、選んでよい状態にする", "scheduler_job_runner.py:3290、dagrun.py:2687"], size=17)
f.out.append('<rect x="270" y="285" width="710" height="335" rx="10" fill="none" stroke="#8a7f7a" stroke-width="1.6" stroke-dasharray="7 5"/>')
f.text(290, 311, "critical section（一度に一つのスケジューラーだけ）", 15, True)
f.text(960, 311, "scheduler_job_runner.py", 14, anchor="end")
f.box(290, 322, 680, 56, "_acquire_pool_capacity :692", ["プールの行にロックを掛け、空いている枠を数える"], size=16, sub=14.5)
f.box(290, 400, 680, 56, "_build_schedulable_tis_query :1046", ["重みの大きい順、論理日時の古い順に並べ、先頭から取り出す"], "red", size=16, sub=14.5)
f.box(290, 478, 680, 56, "_select_task_instances_to_queue :741", ["一つずつ、プール・同時数・エグゼキューターの空きと照らす"], size=16, sub=14.5)
f.box(290, 556, 680, 56, "_mark_task_instances_queued :1156", ["選んだタスクの状態を、まとめて書き換える"], size=16, sub=14.5)
f.arrow((630, 378), (630, 398))
f.arrow((630, 456), (630, 476))
f.arrow((630, 534), (630, 554))
f.save("ch35/01_scheduling-path")
