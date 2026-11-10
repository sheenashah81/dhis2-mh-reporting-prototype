#!/usr/bin/env python3
"""Run the three adolescent screening validation rules in DHIS2 and report violations.

Run:  python3 scripts/run_dhis2_validation.py [--expect N]
Checks data set AMH_MONTHLY for Sri Lanka (LKA), October-December 2025, and prints each
violation (rule, clinic, month, the two values). Exit 0 if the number of violations equals
N (default 0). SYNTHETIC data only. Env: DHIS2_URL, DHIS2_USER, DHIS2_PASSWORD.
"""
import argparse
import base64
import json
import os
import sys
import urllib.request

URL = os.environ.get("DHIS2_URL", "http://localhost:8080").rstrip("/")
AUTH = "Basic " + base64.b64encode(
    f"{os.environ.get('DHIS2_USER', 'admin')}:{os.environ.get('DHIS2_PASSWORD', 'district')}".encode()).decode()


def call(method, path, body=None):
    req = urllib.request.Request(URL + path, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": AUTH, "Content-Type": "application/json", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--expect", type=int, default=0, help="expected number of violations")
    n = ap.parse_args().expect
    ds = call("GET", "/api/dataSets?filter=code:eq:AMH_MONTHLY&fields=id")["dataSets"][0]["id"]
    lka = call("GET", "/api/organisationUnits?filter=code:eq:LKA&fields=id")["organisationUnits"][0]["id"]
    found = call("POST", "/api/dataAnalysis/validationRules",
                 {"ds": ds, "startDate": "2025-10-01", "endDate": "2025-12-31", "ou": lka, "notification": False, "persist": False})
    print(f"{len(found)} violation(s); expected {n}")
    for v in found:
        print(f"  {v['organisationUnitDisplayName']} | {v['periodDisplayName']} | "
              f"{v['leftSideValue']:g} {v['operator']} {v['rightSideValue']:g} fails | {v['validationRuleDescription']}")
    ok = len(found) == n
    print("RESULT:", "pass" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
