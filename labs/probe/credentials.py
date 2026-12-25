"""Polaris が利用者ごとに渡す一時的な認証情報で、RustFS に何ができるかを確かめる（値は表示しない）。

    uv run --python 3.12 --with boto3 python credentials.py
"""
import base64
import json
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request

import boto3
from botocore.config import Config
from botocore.exceptions import ClientError

K = ["kubectl", "--context", "kind-shiosai-probe", "-n", "probe"]
API = "http://127.0.0.1:18181/api/catalog/v1"


def http(url, data=None, headers=None):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, data, headers or {})))


def attempt(label, f):
    try:
        f()
        print(f"  {label}: できた")
    except (ClientError, urllib.error.HTTPError) as e:
        code = e.response["Error"]["Code"] if isinstance(e, ClientError) else e.code
        print(f"  {label}: 拒否（{code}）")


forwards = [subprocess.Popen([*K, "port-forward", f"svc/{s}", p], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            for s, p in (("rustfs-svc", "19000:9000"), ("polaris", "18181:8181"))]
try:
    time.sleep(3)
    for user in ("spark", "reader"):
        raw = subprocess.check_output([*K, "get", "secret", f"polaris-{user}", "-o", "jsonpath={.data.credential}"])
        cid, csec = base64.b64decode(raw).decode().split(":")
        token = http(API + "/oauth/tokens", urllib.parse.urlencode({
            "grant_type": "client_credentials", "client_id": cid, "client_secret": csec,
            "scope": "PRINCIPAL_ROLE:ALL"}).encode())["access_token"]
        auth = {"Authorization": "Bearer " + token, "X-Iceberg-Access-Delegation": "vended-credentials"}
        t = http(API + "/shiosai/namespaces/market/tables/orders_stream", headers=auth)
        c, loc = t["config"], t["metadata"]["location"]
        print(user, "/ 渡された項目:", sorted(k for k in c if "s3." in k or "expir" in k))
        if "s3.session-token-expires-at-ms" in c:
            print("  有効期間（分）:", round((int(c["s3.session-token-expires-at-ms"]) / 1000 - time.time()) / 60))
        s3 = boto3.client("s3", endpoint_url="http://127.0.0.1:19000", region_name="us-east-1",
                          aws_access_key_id=c["s3.access-key-id"], aws_secret_access_key=c["s3.secret-access-key"],
                          aws_session_token=c.get("s3.session-token"), config=Config(s3={"addressing_style": "path"}))
        key = t["metadata-location"].split("/", 3)[3]
        prefix = loc.split("/", 3)[3]
        attempt("自分の表を読む", lambda: s3.get_object(Bucket="shiosai-lake", Key=key))
        attempt("自分の表の場所に書く", lambda: s3.put_object(Bucket="shiosai-lake", Key=prefix + "/probe.txt", Body=b"x"))
        attempt("別の場所に書く", lambda: s3.put_object(Bucket="shiosai-lake", Key="warehouse/other/probe.txt", Body=b"x"))
        attempt("書いたものを消す", lambda: s3.delete_object(Bucket="shiosai-lake", Key=prefix + "/probe.txt"))
        attempt("バケットの一覧", lambda: print("   ", [b["Name"] for b in s3.list_buckets()["Buckets"]]))
finally:
    for f in forwards:
        f.terminate()
