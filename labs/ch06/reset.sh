#!/usr/bin/env bash
# 第6章：HDFS のコンテナーと、データの入ったボリュームを消す。--list は対象の表示だけ
set -euo pipefail
cd "$(dirname "$0")"
if [ "${1:-}" = --list ]; then
  docker ps -a --filter label=com.docker.compose.project=shiosai-hdfs --format '  コンテナー {{.Names}}'
  docker volume ls --filter name=^shiosai-hdfs- --format '  ボリューム {{.Name}}'
  exit
fi
docker compose down --volumes --remove-orphans
