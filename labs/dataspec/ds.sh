#!/usr/bin/env bash
# データセットと指標の仕様を扱う道具。何も付けずに打つと、使い方が出る
here=$(cd "$(dirname "$0")" && pwd)
export PYTHONPATH=$here/.. PYTHONDONTWRITEBYTECODE=1
run() { uv run -q --python 3.12 --with pydantic==2.14.4 --with pyyaml==6.0.5 --with sqlglot==30.41.0 "$@"; }
if [ "$1" = test ]; then run --with pytest==9.1.1 --with duckdb==2.0.1 python -m pytest -p no:cacheprovider -q "$here/tests" "${@:2}"
else run python -m dataspec "$@"; fi
