# 縦の一本の確認（probe）

執筆の前に、版の組合せが動くかを確かめたときのファイルです。本文の教材ではありません。結果は [design/03](../../design/03-環境と前提.md) の 4 にあります。

```text
orders.py → Kafka（orders-events）→ Flink → Iceberg（Polaris ＋ RustFS）→ Spark
```

| ファイル | 役割 |
|---|---|
| `kind.yaml` | クラスター `shiosai-probe`（2 ノード） |
| `rustfs-values.yaml`、`polaris-values.yaml` | Helm の値 |
| `kafka.yaml`、`flink-session.yaml`、`spark.yaml` | Kafka、Flink のセッションクラスター、Spark を実行する Pod |
| `flink.Dockerfile`、`spark.Dockerfile` | Iceberg などの jar を足したイメージ |
| `setup.py` | バケット、カタログ、利用者（`flink`・`spark`・`reader`）と権限を作る |
| `orders.py` | 正解の分かる注文を作る |
| `stream.sql`、`flink-sql.sh` | Kafka から Iceberg へ書き続けるジョブと、その実行 |
| `spark-sql.sh` | 利用者を選んで Spark から SQL を実行する |
| `credentials.py` | 一時的な認証情報でできることを確かめる |

## 手順

`KC` は `kubectl --context kind-shiosai-probe -n probe`、`HC` は `helm --kube-context kind-shiosai-probe -n probe` の略です。

1. `kind create cluster --config kind.yaml --image kindest/node:v1.35.8`
2. Dockerfile の `COPY` にある jar を Maven Central から取り、`shiosai-flink:probe` と `shiosai-spark:probe` を作って `kind load docker-image` で入れる。
3. 名前空間 `probe` と、二つの Secret を乱数で作る。`rustfs-root`（`RUSTFS_ACCESS_KEY`、`RUSTFS_SECRET_KEY`）と、`polaris-root`（`bootstrap` に `POLARIS,root,<値>`、`credential` に `root:<値>`）。
4. Helm で入れる。
   - `HC install rustfs rustfs/rustfs --version 1.1.0 -f rustfs-values.yaml`（`https://charts.rustfs.com`）
   - `HC install polaris polaris/polaris --version 1.9.1 -f polaris-values.yaml`（`https://downloads.apache.org/polaris/helm-chart`）
   - `HC install strimzi oci://quay.io/strimzi-helm/strimzi-kafka-operator --version 1.4.0`
   - `HC install flink-operator flink-op/flink-kubernetes-operator --version 1.16.1 --set webhook.create=false`（`https://downloads.apache.org/flink/flink-kubernetes-operator-1.16.1/`）
5. `KC apply -f kafka.yaml`、`uv run --python 3.12 --with boto3 python setup.py`、`KC apply -f flink-session.yaml -f spark.yaml`
6. 注文を流し、ジョブを始め、Spark で数える。

```bash
python3 orders.py 1 200000 | kubectl --context kind-shiosai-probe -n probe exec -i shiosai-kafka-dual-role-0 -- bin/kafka-console-producer.sh --bootstrap-server localhost:9092 --topic orders-events
./flink-sql.sh stream.sql
./spark-sql.sh spark "SELECT count(*), sum(amount) FROM shiosai.market.orders_stream"
```

Polaris の内容はメモリーだけに置いているので、Polaris の Pod を作り直すと、カタログと利用者が消えます。
