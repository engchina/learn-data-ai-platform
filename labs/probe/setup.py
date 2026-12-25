"""バケット shiosai-lake、Polaris のカタログ shiosai、利用者 flink・spark・reader を作る。

    uv run --python 3.12 --with boto3 python setup.py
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

K = ["kubectl", "--context", "kind-shiosai-probe", "-n", "probe"]


def secret(name):
    data = json.loads(subprocess.check_output([*K, "get", "secret", name, "-o", "json"]))["data"]
    return {k: base64.b64decode(v).decode() for k, v in data.items()}


def call(method, path, body=None, token=None, form=False):
    data = None if body is None else (urllib.parse.urlencode(body) if form else json.dumps(body)).encode()
    req = urllib.request.Request("http://127.0.0.1:18181" + path, data, method=method)
    req.add_header("Content-Type", "application/x-www-form-urlencoded" if form else "application/json")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    try:
        raw = urllib.request.urlopen(req).read()
    except urllib.error.HTTPError as e:
        raise SystemExit(f"{method} {path}: {e.code} {e.read().decode()}")
    return json.loads(raw) if raw else None


forwards = [subprocess.Popen([*K, "port-forward", f"svc/{s}", p], stdout=subprocess.DEVNULL)
            for s, p in (("rustfs-svc", "19000:9000"), ("polaris", "18181:8181"))]
try:
    time.sleep(3)
    root = secret("rustfs-root")
    s3 = boto3.client("s3", endpoint_url="http://127.0.0.1:19000", region_name="us-east-1",
                      aws_access_key_id=root["RUSTFS_ACCESS_KEY"], aws_secret_access_key=root["RUSTFS_SECRET_KEY"],
                      config=Config(s3={"addressing_style": "path"}))
    s3.create_bucket(Bucket="shiosai-lake")
    print("buckets:", [b["Name"] for b in s3.list_buckets()["Buckets"]])

    cid, csec = secret("polaris-root")["credential"].split(":")
    token = call("POST", "/api/catalog/v1/oauth/tokens", form=True, body={
        "grant_type": "client_credentials", "client_id": cid, "client_secret": csec,
        "scope": "PRINCIPAL_ROLE:ALL"})["access_token"]
    m = "/api/management/v1"
    call("POST", m + "/catalogs", token=token, body={"catalog": {
        "name": "shiosai", "type": "INTERNAL",
        "properties": {"default-base-location": "s3://shiosai-lake/warehouse"},
        "storageConfigInfo": {"storageType": "S3", "allowedLocations": ["s3://shiosai-lake/warehouse"],
                              "endpoint": "http://rustfs-svc:9000", "pathStyleAccess": True, "region": "us-east-1"}}})
    roles = {"writer": ["CATALOG_MANAGE_CONTENT"],
             "reader": ["NAMESPACE_LIST", "NAMESPACE_READ_PROPERTIES", "TABLE_LIST", "TABLE_READ_PROPERTIES", "TABLE_READ_DATA"]}
    for role, privileges in roles.items():
        call("POST", f"{m}/catalogs/shiosai/catalog-roles", token=token, body={"catalogRole": {"name": role}})
        for p in privileges:
            call("PUT", f"{m}/catalogs/shiosai/catalog-roles/{role}/grants", token=token,
                 body={"grant": {"type": "catalog", "privilege": p}})
    for user, role in (("flink", "writer"), ("spark", "writer"), ("reader", "reader")):
        c = call("POST", m + "/principals", token=token, body={"principal": {"name": user}})["credentials"]
        call("POST", m + "/principal-roles", token=token, body={"principalRole": {"name": user}})
        call("PUT", f"{m}/principals/{user}/principal-roles", token=token, body={"principalRole": {"name": user}})
        call("PUT", f"{m}/principal-roles/{user}/catalog-roles/shiosai", token=token, body={"catalogRole": {"name": role}})
        subprocess.run([*K, "create", "secret", "generic", f"polaris-{user}",
                        f"--from-literal=credential={c['clientId']}:{c['clientSecret']}"], check=True)
finally:
    for f in forwards:
        f.terminate()
