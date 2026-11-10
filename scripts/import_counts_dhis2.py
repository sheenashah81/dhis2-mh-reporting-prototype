#!/usr/bin/env python3
"""Send the monthly counts derived from the FHIR server to DHIS2, then read them back.

Pipeline step B1 (docs/requirements-architecture-package.md, section 6): the counts in
data/synthetic/derived_counts.json (made by scripts/derive_counts.py) are imported as DHIS2
data values. Clinics and data elements are matched by CODE, not by internal id, so the
codes must match exactly (TESTFAC-A..C, AMH_VISITS ...). Only aggregate counts are sent
(requirement IR-18); no individual record leaves the FHIR server. SYNTHETIC data only.

Run:  python3 scripts/import_counts_dhis2.py
Env:  DHIS2_URL (default http://localhost:8080), DHIS2_USER (admin), DHIS2_PASSWORD
Refuses non-localhost servers unless ALLOW_REMOTE=1. Safe to re-run (values update in place).
Exit 0 only if the values read back equal the derived counts.
"""
import base64
import calendar
import json
import os
import sys
import urllib.request
from urllib.parse import quote, urlparse

URL = os.environ.get("DHIS2_URL", "http://localhost:8080").rstrip("/")
AUTH = "Basic " + base64.b64encode(
    f"{os.environ.get('DHIS2_USER', 'admin')}:{os.environ.get('DHIS2_PASSWORD', 'district')}".encode()).decode()
HERE = os.path.dirname(__file__)
SRC = os.path.join(HERE, "..", "data", "synthetic", "derived_counts.json")
DATASET_CODE = "AMH_MONTHLY"


def call(method, path, body=None):
    req = urllib.request.Request(URL + path, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": AUTH, "Content-Type": "application/json", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.load(r)


def main():
    host = urlparse(URL).hostname
    if host not in ("localhost", "127.0.0.1") and os.environ.get("ALLOW_REMOTE") != "1":
        sys.exit(f"Refusing to send to {host}: not localhost. Set ALLOW_REMOTE=1 only for synthetic data.")
    counts = json.load(open(SRC))["counts"]
    values = [{"dataElement": de, "orgUnit": key.split("|")[0], "period": key.split("|")[1], "value": str(v)}
              for key, c in counts.items() for de, v in c.items()]
    res = call("POST", "/api/dataValueSets?dataElementIdScheme=CODE&orgUnitIdScheme=CODE&importStrategy=CREATE_AND_UPDATE",
               {"dataValues": values})
    cnt = res.get("response", {}).get("importCount", res.get("importCount", {}))
    print(f"sent {len(values)} values; DHIS2 says: {res.get('response', {}).get('status', res.get('status'))}, {cnt}")
    conflicts = res.get("response", {}).get("conflicts", res.get("conflicts", []))
    for c in conflicts:
        print("  CONFLICT:", c)

    # read back and compare (the read side takes internal ids, so look up the country unit by code)
    ds = call("GET", f"/api/dataSets?filter=code:eq:{DATASET_CODE}&fields=id&paging=false")["dataSets"][0]["id"]
    country = call("GET", "/api/organisationUnits?filter=code:eq:LKA&fields=id&paging=false")["organisationUnits"][0]["id"]
    periods = sorted({k.split("|")[1] for k in counts})
    q = (f"/api/dataValueSets?dataSet={ds}&orgUnit={country}&children=true"
         f"&startDate={periods[0][:4]}-{periods[0][4:]}-01"
         f"&endDate={periods[-1][:4]}-{periods[-1][4:]}-{calendar.monthrange(int(periods[-1][:4]), int(periods[-1][4:]))[1]}"
         f"&dataElementIdScheme=CODE&orgUnitIdScheme=CODE")
    back = {}
    for dv in call("GET", q).get("dataValues", []):
        back.setdefault(f"{dv['orgUnit']}|{dv['period']}", {})[dv["dataElement"]] = int(dv["value"])
    ok = not conflicts
    for k in sorted(set(counts) | set(back)):
        same = counts.get(k) == back.get(k)
        ok &= same
        print(("OK " if same else "BAD"), k, back.get(k) if same else f"DHIS2 has {back.get(k)}, expected {counts.get(k)}")
    print("RESULT:", "pass: DHIS2 values equal the counts derived from FHIR" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
