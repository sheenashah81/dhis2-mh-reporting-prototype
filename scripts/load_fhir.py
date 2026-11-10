#!/usr/bin/env python3
"""Load the SYNTHETIC bundle into the local FHIR server and verify what arrived.

Run:  python3 scripts/load_fhir.py            (server must be running, see fhir/docker-compose.yml)
Env:  FHIR_BASE  (default http://localhost:8090/fhir)

Safe to re-run: the bundle uses fixed ids (PUT), so a second load updates in place.
Refuses to run against any server other than localhost unless ALLOW_REMOTE=1,
so synthetic data is never sent to a shared server by accident.
Uses only the Python standard library.
"""
import json
import os
import sys
import urllib.request
from collections import Counter
from urllib.parse import quote, urlparse

BASE = os.environ.get("FHIR_BASE", "http://localhost:8090/fhir").rstrip("/")
HERE = os.path.dirname(__file__)
BUNDLE = os.path.join(HERE, "..", "data", "synthetic", "bundle.json")
TAG = quote("https://example.org/illustrative/data-status|synthetic", safe="")


def call(method, path, body=None):
    req = urllib.request.Request(BASE + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Content-Type": "application/fhir+json", "Accept": "application/fhir+json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def main():
    host = urlparse(BASE).hostname
    if host not in ("localhost", "127.0.0.1") and os.environ.get("ALLOW_REMOTE") != "1":
        sys.exit(f"Refusing to load into {host}: not localhost. Set ALLOW_REMOTE=1 only for synthetic data.")
    bundle = json.load(open(BUNDLE))
    want = Counter(e["resource"]["resourceType"] for e in bundle["entry"])
    result = call("POST", "", bundle)
    bad = [e for e in result.get("entry", []) if not e["response"]["status"].startswith(("200", "201"))]
    print(f"loaded {len(result.get('entry', []))} entries, {len(bad)} failed")
    ok = not bad
    for rt, n in sorted(want.items()):
        got = call("GET", f"/{rt}?_tag={TAG}&_summary=count")["total"]
        flag = "OK " if got == n else "BAD"
        ok &= got == n
        print(f"  {flag} {rt}: expected {n}, server has {got} tagged synthetic")
    # nothing on the server should lack the synthetic tag
    for rt in want:
        total = call("GET", f"/{rt}?_summary=count")["total"]
        tagged = call("GET", f"/{rt}?_tag={TAG}&_summary=count")["total"]
        if total != tagged:
            ok = False
            print(f"  BAD {rt}: {total - tagged} resources are not tagged synthetic")
    print("RESULT:", "pass" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
