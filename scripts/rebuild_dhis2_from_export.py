#!/usr/bin/env python3
"""Rebuild the Sri Lanka adolescent screening build on a fresh, empty DHIS2 from data/dhis2-metadata.json.

Steps (each safe to repeat):
  default      import the exported metadata (organisation units, data elements, data set, validation rules,
               charts, dashboards) and switch on Yearly and Monthly analytics output.
  --analytics  rebuild the analytics tables. Run this AFTER the counts have been imported, because charts
               read the analytics tables, not the stored values.

Run:  DHIS2_URL=http://localhost:8081 python3 scripts/rebuild_dhis2_from_export.py
Env:  DHIS2_URL (default http://localhost:8080), DHIS2_USER (admin), DHIS2_PASSWORD (the DHIS2 default).
Refuses any server other than this computer unless ALLOW_REMOTE=1. Uses only the Python standard library.
"""
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

URL = os.environ.get("DHIS2_URL", "http://localhost:8080").rstrip("/")
AUTH = "Basic " + base64.b64encode(
    f"{os.environ.get('DHIS2_USER', 'admin')}:{os.environ.get('DHIS2_PASSWORD', 'district')}".encode()).decode()
EXPORT = Path(__file__).resolve().parent.parent / "data" / "dhis2-metadata.json"


def call(method, path, body=None):
    req = urllib.request.Request(URL + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": AUTH, "Content-Type": "application/json",
                                          "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        text = r.read().decode()
        return json.loads(text) if text else {}


def import_metadata():
    report = call("POST", "/api/metadata?importStrategy=CREATE_AND_UPDATE&atomicMode=NONE",
                  json.loads(EXPORT.read_text(encoding="utf-8")))
    stats = report.get("response", report).get("stats", {})
    print("metadata import:", report.get("status"), stats)
    if report.get("status") != "OK" or stats.get("ignored"):
        sys.exit("metadata import did not complete cleanly; see the DHIS2 response above")
    # not part of the export: without Monthly here, monthly charts return no rows
    call("POST", "/api/configuration/dataOutputPeriodTypes", [{"name": "Yearly"}, {"name": "Monthly"}])
    types = [p["name"] for p in call("GET", "/api/configuration/dataOutputPeriodTypes")]
    assert {"Yearly", "Monthly"} <= set(types), types
    print("analytics output period types:", types)


def rebuild_analytics():
    before = call("GET", "/api/system/info").get("lastAnalyticsTableSuccess", "")
    call("POST", "/api/resourceTables/analytics")
    for _ in range(90):
        time.sleep(2)
        now = call("GET", "/api/system/info").get("lastAnalyticsTableSuccess", "")
        if now and now != before:
            print("analytics tables rebuilt:", now)
            return
    sys.exit("analytics tables did not finish within 3 minutes")


def main():
    host = urlparse(URL).hostname
    if host not in ("localhost", "127.0.0.1") and os.environ.get("ALLOW_REMOTE") != "1":
        sys.exit(f"Refusing to send to {host}: not localhost. Set ALLOW_REMOTE=1 only for a throwaway instance.")
    if "--analytics" in sys.argv:
        rebuild_analytics()
    else:
        import_metadata()


if __name__ == "__main__":
    main()
