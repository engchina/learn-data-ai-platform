#!/usr/bin/env bash
# SQL ファイルを Flink のセッションクラスターで実行する。  ./flink-sql.sh stream.sql
# Pod の中の既定は execution.target=kubernetes-session で、Service を読む権限がなく失敗するため、REST へ直接つなぐ。
set -euo pipefail
K="kubectl --context kind-shiosai-probe -n probe"
JM=$($K get pod -l app=shiosai-flink,component=jobmanager -o name)
$K exec -i "$JM" -c flink-main-container -- bash -c '
  umask 077; f=$(mktemp); trap "rm -f $f" EXIT
  sed "s|__CREDENTIAL__|$POLARIS_CREDENTIAL|" > "$f"
  timeout 90 /opt/flink/bin/sql-client.sh -Dexecution.target=remote -Drest.address=localhost -Drest.port=8081 -f "$f"' < "$1" 2>&1 |
  sed -E "s/('credential' = ')[^']*/\1***/"
