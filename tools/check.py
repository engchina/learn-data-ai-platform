"""原稿のリンクと図を検査する（GitHub Actions でも動かす）。

    python3 tools/check.py

- README.md・design/・course/ の相対リンクと画像のパスが実在するか
- images/ の図のファイル名が images/chNN/NN_名前.png（.svg）の規則に合っているか
- 原稿に、IP アドレスや OCID のような書いてはいけない値がないか
- labctl の「本書の版」が design/03 の表にあるか
- 本になる文章（README.md・course/・図の SVG・tools/publish.py）が、本書の企画のもとになった求人に触れていないか
外部のリンク（https://）は lychee で別に検査する。archive/v1/ は前版なので対象にしない。
"""
import ast
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")
FIGURE = re.compile(r"(ch\d{2}|appendix)/\d{2}_[a-z0-9-]+\.(png|svg)$|appendix/[A-E]-\d{2}_[a-z0-9-]+\.(png|svg)$")
SECRET = [(re.compile(r"ocid1\.[a-z0-9]+\.oc1\.[a-z0-9-]*\.[a-z0-9]{20,}"), "OCID"),
          (re.compile(r"(?<![\d.])(?!(?:127|10|0)\.)(\d{1,3}\.){3}\d{1,3}(?![\d.])"), "IP アドレス")]
RECRUIT = re.compile(r"求人|募集要件|募集要項|職務記述|海報|海报|招聘")
ALLOWED_IP = {"0.0.0.0", "127.0.0.1"}


def documents():
    yield ROOT / "README.md"
    yield from sorted((ROOT / "design").glob("*.md"))
    yield from sorted((ROOT / "course").rglob("*.md"))


def book_text():
    yield ROOT / "README.md"
    yield ROOT / "tools" / "publish.py"  # 扉と部の説明
    yield from sorted((ROOT / "course").rglob("*.md"))
    yield from sorted((ROOT / "images").rglob("*.svg"))


def book_versions():
    """labctl の本書の版（BOOK）のうち、design/03 の版の表と違うもの。"""
    table = (ROOT / "design" / "03-環境と前提.md").read_text(encoding="utf-8")
    source = re.search(r"^BOOK = (\{.*?\})", (ROOT / "labctl").read_text(encoding="utf-8"), re.S | re.M).group(1)
    return [f"labctl: {k} {v} が design/03 にありません" for k, v in ast.literal_eval(source).items() if not re.search(rf"(?<![\d.]){re.escape(v)}(?!\d)", table)]


def main():
    problems = book_versions()
    for doc in book_text():
        for word in sorted(set(RECRUIT.findall(doc.read_text(encoding="utf-8")))):
            problems.append(f"{doc.relative_to(ROOT)}: 本の中で求人に触れています: {word}")
    for doc in documents():
        text = doc.read_text(encoding="utf-8")
        rel = doc.relative_to(ROOT)
        prose = re.sub(r"```.*?```", "", text, flags=re.S)  # コードブロックの中の例は検査しない
        for target in LINK.findall(prose):
            if re.match(r"[a-z]+:", target) or target.startswith("#"):
                continue
            path = (doc.parent / unquote(target.split("#")[0])).resolve()
            if not path.exists():
                problems.append(f"{rel}: リンク先がありません: {target}")
        for pattern, kind in SECRET:
            for m in pattern.finditer(text):
                value = m.group(0)
                if kind == "IP アドレス" and (value in ALLOWED_IP or any(int(x) > 255 for x in value.split("."))):
                    continue
                problems.append(f"{rel}: {kind}のような値があります: {value}")
    for image in sorted((ROOT / "images").rglob("*")) if (ROOT / "images").exists() else []:
        if image.is_file() and not FIGURE.search(image.relative_to(ROOT / "images").as_posix()):
            problems.append(f"図のファイル名が規則に合いません: {image.relative_to(ROOT)}")
    print("\n".join(problems) or "問題はありません")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
