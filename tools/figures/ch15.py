"""第15章の図"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from draw import Fig  # noqa: E402

f = Fig(1000, 600)
f.box(30, 40, 270, 130, "Spark", ["利用者 spark、または viewer", "計算する"], "gray")
f.box(610, 40, 360, 130, "Polaris（カタログ shiosai）", ["表の名前、いまの版の場所", "だれが、何をしてよいか"], "red")
f.box(610, 420, 360, 130, "RustFS（shiosai-lake）", ["データとメタデータのファイル"], "gray")
f.box(610, 240, 360, 90, "PostgreSQL", ["カタログの内容を保存する"], "white", size=17)
f.arrow((300, 70), (606, 70), label="① 利用者の認証情報を送る", at=(453, 60))
f.arrow((606, 105), (304, 105), label="② 表の場所と、一時的なキーを返す", at=(453, 128), color="red")
f.arrow((165, 170), (165, 485), (606, 485), label="③ 一時的なキーで、その表のファイルだけを読み書きする", at=(385, 510))
f.arrow((790, 170), (790, 236))
f.arrow((940, 170), (985, 200), (985, 485), (974, 485), dash=True)
f.text(600, 385, "②のキーは、Polaris が RustFS に頼んで作る（点線）", 14.5, anchor="middle")
f.save("ch15/01_catalog")
