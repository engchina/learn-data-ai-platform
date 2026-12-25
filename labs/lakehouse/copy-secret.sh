#!/usr/bin/env bash
# 名前空間 lakehouse の Secret を、ほかの名前空間へ写す。値は画面に出さない
#   copy-secret.sh <Secret の名前> <写す先の名前空間>
K="kubectl --context kind-shiosai-a"
$K -n lakehouse get secret "$1" -o json |
  python3 -c '
import json, sys
s = json.load(sys.stdin)
s["metadata"] = {"name": s["metadata"]["name"]}
print(json.dumps(s))' | $K -n "$2" apply -f -
