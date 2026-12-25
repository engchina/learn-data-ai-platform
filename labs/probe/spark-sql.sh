#!/usr/bin/env bash
# Spark から SQL を実行する。  ./spark-sql.sh spark|reader "SQL"
set -euo pipefail
kubectl --context kind-shiosai-probe -n probe exec -i deploy/spark -- bash -c '
  [ "$1" = reader ] && C=$READER_CREDENTIAL || C=$SPARK_CREDENTIAL
  p=spark.sql.catalog.shiosai
  # 作業場所を毎回分ける。共有すると、組込みの Derby（metastore_db）を取り合って二つ目が起動しない
  umask 077; d=$(mktemp -d); f=$d/spark.conf; trap "rm -rf $d" EXIT
  cat > "$f" <<X
spark.master local[4]
spark.driver.memory 3g
spark.ui.enabled false
spark.sql.extensions org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions
$p org.apache.iceberg.spark.SparkCatalog
$p.type rest
$p.uri http://polaris:8181/api/catalog
$p.warehouse shiosai
$p.scope PRINCIPAL_ROLE:ALL
$p.header.X-Iceberg-Access-Delegation vended-credentials
$p.credential $C
X
  cd "$d" && /opt/spark/bin/spark-sql --properties-file "$f" -e "$2"' _ "$1" "$2"
