#!/usr/bin/env python3
"""WSL2 から、Windows 側の撮影用 Chrome（CDP のポート 9333）を使えるようにする。

WSL2 の既定のネットワーク（NAT）では、WSL の 127.0.0.1 と Windows の 127.0.0.1 は別のものです。
Chrome のデバッグ用のポートは Windows の 127.0.0.1 だけで待ち受けるので、そのままでは tools/shoot.py からつながりません。
ここでは WSL の 127.0.0.1:9333 で待ち受け、接続ごとに powershell.exe を起動して標準入出力で中継します。
ファイアウォール、ポート転送（netsh）、.wslconfig は変えません。

使い方:
    python3 tools/chrome.py open [URL]   # 撮影用のプロファイルで Windows の Chrome を開く（ふだんの Chrome とは別）
    （順番を守る。先に bridge を動かすと、WSL の中継が Windows 側の 9333 を先に取り、Chrome につながらない）
    python3 tools/chrome.py bridge       # 中継する（撮影の間、動かしておく。Ctrl+C で終わる）
    uv run --with playwright --with pillow python tools/shoot.py tabs   # 別の端末で
"""
import socketserver
import subprocess
import sys

PORT = 9333
PROFILE = "learn-data-ai-platform-chrome"  # %LOCALAPPDATA% の下に作る撮影専用のプロファイル
POWERSHELL = ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command"]
OPEN = """
$dir = Join-Path $env:LOCALAPPDATA '{profile}'
$exe = Join-Path $env:ProgramFiles 'Google\\Chrome\\Application\\chrome.exe'
Start-Process -FilePath $exe -ArgumentList @(
  "--user-data-dir=`"$dir`"", '--remote-debugging-port={port}', '--remote-allow-origins=http://127.0.0.1:{port}',
  '--lang=ja-JP', '--no-first-run', '--no-default-browser-check', '{url}')
"""
RELAY = f"""
$c = New-Object Net.Sockets.TcpClient('127.0.0.1', {PORT}); $c.NoDelay = $true; $s = $c.GetStream()
$up = [Console]::OpenStandardInput().CopyToAsync($s); $down = $s.CopyToAsync([Console]::OpenStandardOutput())
[void][Threading.Tasks.Task]::WaitAny($up, $down); $c.Close()
"""


class Relay(socketserver.BaseRequestHandler):
    def handle(self):
        fd = self.request.fileno()
        subprocess.run([*POWERSHELL, RELAY], stdin=fd, stdout=fd, cwd="/mnt/c")


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "open":
        url = sys.argv[2] if len(sys.argv) > 2 else "about:blank"
        if "'" in url or '"' in url:
            sys.exit("URL に引用符は使えません")
        subprocess.run([*POWERSHELL, OPEN.format(profile=PROFILE, port=PORT, url=url)], check=True, cwd="/mnt/c")
    elif cmd == "bridge":
        with Server(("127.0.0.1", PORT), Relay) as server:
            print(f"127.0.0.1:{PORT} を Windows の Chrome へ中継しています", flush=True)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
