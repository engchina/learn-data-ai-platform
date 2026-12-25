#!/usr/bin/env python3
"""原稿の ```bash のコマンドを上から順に動かし、出力を検証記録に残して、結果の欄へ書き込む。

    python3 tools/run_book.py 5                 # 第5章を最初から
    python3 tools/run_book.py 5 --from "Step 3" # その見出しから
    python3 tools/run_book.py 5 --to "Step 4"   # その見出しの手前まで
    python3 tools/run_book.py 5 --only stop,back  # その手順だけ（ほかは export だけを効かせる）
    python3 tools/run_book.py 5 --list          # 動かすコマンドを表示するだけ

- 一つの bash で続けて動かすので、`cd` と `export` は次のコマンドへ引き継ぐ。最初の場所はリポジトリの最上位。
- コマンドのすぐ後ろに `<!-- result sh-ch05 stop -->` があれば、出力をその手順として記録する。
- すぐ前に `<!-- run: skip -->` があるコマンドは動かさない（画面の操作や、動かさずに見せるもの）。
- 結果の欄がないコマンドが失敗したら止める。失敗を見せるコマンドには、結果の欄を付ける。
"""
import json
import os
import re
import signal
import socket
import subprocess
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ITEM = re.compile(r"^(?P<head>#{2,3} [^\n]+)$|(?P<skip><!-- run: skip[^\n]*-->\n+)?^```bash\n(?P<code>.*?)^```\n"
                  r"(?:\n*<!-- result (?P<log>\S+) (?P<step>\S+)[^\n]*-->)?", re.S | re.M)


def mask(text):
    text = re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", text).replace("\r\n", "\n")
    text = "\n".join(line.split("\r")[-1] for line in text.split("\n"))
    text = text.replace(str(ROOT), "~/learn-data-ai-platform").replace(os.path.expanduser("~"), "~")
    text = text.replace(socket.gethostname(), "<端末>")
    text = re.sub(r"(?<![\d.])10\.244\.\d+\.\d+(?![\d.])", "<POD_IP>", text)
    text = re.sub(r"(?<![\d.])10\.96\.\d+\.\d+(?![\d.])", "<CLUSTER_IP>", text)
    return re.sub(r"(?<![\d.])(?:172|192|10)\.\d{1,3}\.\d{1,3}\.\d{1,3}(?![\d.])", "<IP>", text).rstrip()


def record(log, step, command, code, text):
    path = ROOT / "verification/logs" / f"{log}.json"
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"steps": {}}
    data["steps"][step] = {"command": mask(command), "exit": code,
                           "at": datetime.now().astimezone().isoformat(timespec="seconds"), "pages": [{"text": text}]}
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def option(name):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else None


def main():
    number = int(sys.argv[1])
    source = next((ROOT / "course").rglob(f"ch{number:02d}.md"))
    begin, end, limit = option("--from"), option("--to"), int(option("--timeout") or 900)
    only = set((option("--only") or "").split(",")) - {""}
    active = begin is None
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "ANTHROPIC"))}
    shell = subprocess.Popen(["bash", "--norc"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             cwd=ROOT, env=env, text=True, start_new_session=True)
    failed = 0
    for m in ITEM.finditer(source.read_text(encoding="utf-8")):
        if m["head"]:
            title = m["head"].lstrip("# ")
            if end and title.startswith(end):
                break
            active = active or title.startswith(begin)
            if active and not only:
                print(f"\n## {title}", flush=True)
            continue
        if m["skip"]:
            continue
        if not active or (only and m["step"] not in only):  # 動かさない手順も、環境変数だけは効かせる
            for line in re.findall(r"^(?:export|unset) .*$", m["code"], re.M):
                shell.stdin.write(line + "\n")
            continue
        print("$ " + m["code"].rstrip().replace("\n", "\n  "), flush=True)
        if "--list" in sys.argv:
            continue
        with tempfile.NamedTemporaryFile("w", suffix=".sh", delete=False) as f:
            f.write(m["code"])
        mark, began = f"__done_{time.time_ns()}__", time.time()
        signal.signal(signal.SIGALRM, lambda *_: (os.killpg(shell.pid, signal.SIGKILL)))
        signal.alarm(limit)
        shell.stdin.write(f"source {f.name} < /dev/null\nprintf '\\n{mark} %s\\n' $?\n")
        shell.stdin.flush()
        out, code = [], None
        for line in shell.stdout:
            if line.startswith(mark):
                code = int(line.split()[1])
                break
            out.append(line)
        signal.alarm(0)
        os.unlink(f.name)
        text = mask("".join(out))
        shown = text.split("\n") if m["log"] else text.split("\n")[-8:]  # 記録しない出力は末尾だけ
        print("\n".join(shown if len(shown) < 60 else shown[:25] + ["…"] + shown[-30:]))
        print(f"[終了コード {code}、{time.time() - began:.1f} 秒{'、' + m['log'] + ' ' + m['step'] if m['log'] else ''}]", flush=True)
        if m["log"]:
            record(m["log"], m["step"], m["code"].rstrip(), code, text)
        if code is None or (code and not m["log"]):
            failed = 1
            print("止めました。直してから --from で続けます")
            break
    shell.stdin.close()
    if "--list" not in sys.argv:
        subprocess.run([sys.executable, ROOT / "tools/fill_results.py"])
    sys.exit(failed)


if __name__ == "__main__":
    main()
