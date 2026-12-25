#!/usr/bin/env python3
"""コマンドを実行し、出力を検証記録（verification/logs/<名前>.json）の手順として残す。

    python3 tools/record.py sh-ch02 nodes -- kubectl get nodes
    python3 tools/record.py sh-ch02 oom --shell "kubectl get pod | tail -1"

原稿の `<!-- result sh-ch02 nodes -->` の欄へ、tools/fill_results.py がこの記録から書き込む。
同じ手順をもう一度記録すると置き換わる。ホームディレクトリと端末の名前は、記録する前に置き換える。
"""
import json
import os
import re
import socket
import subprocess
import sys
from datetime import datetime
from pathlib import Path

LOGS = Path(__file__).resolve().parents[1] / "verification" / "logs"


def main():
    if len(sys.argv) < 5 or sys.argv[3] not in ("--", "--shell"):
        sys.exit(__doc__)
    log, step, mode, cmd = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
    p = subprocess.run(["bash", "-o", "pipefail", "-c", cmd[0]] if mode == "--shell" else cmd,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    text = re.sub(r"\x1b\[[0-9;]*m", "", p.stdout).rstrip()
    text = text.replace(str(LOGS.parents[1]), "~/learn-data-ai-platform").replace(os.path.expanduser("~"), "~").replace(socket.gethostname(), "<端末>")
    path = LOGS / f"{log}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"steps": {}}
    data["steps"][step] = {"command": cmd[0] if mode == "--shell" else " ".join(cmd), "exit": p.returncode,
                           "at": datetime.now().astimezone().isoformat(timespec="seconds"), "pages": [{"text": text}]}
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(text)
    print(f"[{log} {step} 終了コード {p.returncode}]", file=sys.stderr)


if __name__ == "__main__":
    main()
