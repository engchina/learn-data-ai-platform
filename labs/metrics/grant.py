"""Polaris に、mart の表を読むだけの役割 mart-reader と、利用者 metrics を作る。何度動かしても同じ結果になる

    python3 labs/metrics/grant.py
    python3 labs/metrics/grant.py --remove     消す

利用者の認証情報は、名前空間 lakehouse の Secret の polaris-metrics に保存する。
"""
import json
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "lakehouse"))
import kube  # noqa: E402

RIGHTS = ("NAMESPACE_READ_PROPERTIES", "TABLE_LIST", "TABLE_READ_PROPERTIES", "TABLE_READ_DATA")

with kube.forward("polaris", 8181) as url:
    client, secret = kube.secret("polaris-root")["credential"].split(":")
    form = {"grant_type": "client_credentials", "client_id": client, "client_secret": secret, "scope": "PRINCIPAL_ROLE:ALL"}
    bearer = json.loads(kube.http("POST", url + "/api/catalog/v1/oauth/tokens", urllib.parse.urlencode(form).encode())[1])["access_token"]

    def api(method, path, body=None):
        code, raw = kube.http(method, url + "/api/management/v1" + path, json.dumps(body).encode() if body else None,
                              {"Authorization": "Bearer " + bearer, "Content-Type": "application/json"},
                              (409,) if body else (404,))      # 409：もうある、404：もうない
        return code, json.loads(raw) if raw else None

    if sys.argv[1:] == ["--remove"]:
        for path in ("/principals/metrics", "/principal-roles/metrics", "/catalogs/shiosai/catalog-roles/mart-reader"):
            api("DELETE", path)
        sys.exit()

    api("POST", "/catalogs/shiosai/catalog-roles", {"catalogRole": {"name": "mart-reader"}})
    for right in RIGHTS:
        api("PUT", "/catalogs/shiosai/catalog-roles/mart-reader/grants", {"grant": {"type": "namespace", "namespace": ["mart"], "privilege": right}})
    code, made = api("POST", "/principals", {"principal": {"name": "metrics"}})
    if code == 201:                        # 認証情報は、作ったときの一度だけ返る
        kube.save_secret("polaris-metrics", credential=f"{made['credentials']['clientId']}:{made['credentials']['clientSecret']}")
    api("POST", "/principal-roles", {"principalRole": {"name": "metrics"}})
    api("PUT", "/principals/metrics/principal-roles", {"principalRole": {"name": "metrics"}})
    api("PUT", "/principal-roles/metrics/catalog-roles/shiosai", {"catalogRole": {"name": "mart-reader"}})
print("利用者 metrics は、mart の表を読めます。" + ("認証情報を Secret の polaris-metrics に保存しました" if code == 201 else "（もうありました）"))
