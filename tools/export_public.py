"""読者に配る公開用のリポジトリの中身を作る（履歴は持たない）。

    python tools/export_public.py <書き出し先>

置くものは PUBLIC に書いたものだけです。HANDOFF.md・CLAUDE.md・design/ などの執筆用のファイルは入りません。
コミットしてあるものだけを書き出すので、作業中のファイルや raw/ も混ざりません。
"""
import io
import re
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = [".gitignore", "README.md", "labctl", "course", "data", "images", "labs", "book/learn-data-ai-platform-ja.pdf"]
PRIVATE = ["labs/probe"]  # 執筆の前の確認に使っただけのもの
FORBIDDEN = re.compile(r"求人|募集要|職務記述|招聘|海報|海报|HANDOFF|(?<![\w/])design/|/u01/|/root/|@gmail\.com")


def main(out: Path) -> int:
    out.mkdir(parents=True, exist_ok=True)
    for old in out.iterdir():  # 前に書き出したものを消す。.git は残す
        if old.name != ".git":
            shutil.rmtree(old) if old.is_dir() else old.unlink()
    archive = subprocess.check_output(["git", "archive", "HEAD", *PUBLIC], cwd=ROOT)
    tarfile.open(fileobj=io.BytesIO(archive)).extractall(out, filter="data")
    for path in PRIVATE:
        shutil.rmtree(out / path)
    labctl = out / "labctl"
    labctl.write_text(re.sub(r"^# 本書の版。.*$", "# 本書の版", labctl.read_text(encoding="utf-8"), flags=re.M), encoding="utf-8")
    problems, files = [], [p for p in out.rglob("*") if p.is_file() and ".git" not in p.relative_to(out).parts]
    for path in files:
        if path.suffix in (".png", ".pdf"):
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if found := FORBIDDEN.search(line):
                problems.append(f"{path.relative_to(out)}:{number}: 公開しない言葉: {found.group()}")
        if path.suffix == ".md":
            for link in re.findall(r"\]\((?!https?:|#|mailto:)([^)#\s]+)", path.read_text(encoding="utf-8")):
                if not (path.parent / link).exists():
                    problems.append(f"{path.relative_to(out)}: リンク先がない: {link}")
    print("\n".join(problems) or f"{len(files)} ファイルを書き出しました：{out}")
    return bool(problems)


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]).resolve()))
