#!/usr/bin/env python3
"""Derive the four monthly counts per facility from the FHIR server and compare
them with the counts the SYNTHETIC data was built to give (requirement IR-21).

Counts (illustrative form, see docs/system-design.md):
  AMH_VISITS    first-visit encounters in the facility and month
  AMH_SCREENED  of those, encounters with a screening Observation
  AMH_POSITIVE  of those, screening results that are positive
  AMH_REFERRED  of those, positives with a referral (ServiceRequest)
Also checks the three validation rules (referred <= positive <= screened <= visits).

Run:  python3 scripts/derive_counts.py        Env: FHIR_BASE (default http://localhost:8090/fhir)
Writes data/synthetic/derived_counts.json. Standard library only. Exit 0 on match, 1 otherwise.
"""
import json
import os
import sys
import urllib.request

BASE = os.environ.get("FHIR_BASE", "http://localhost:8090/fhir").rstrip("/")
HERE = os.path.dirname(__file__)
OUT = os.path.join(HERE, "..", "data", "synthetic")
HIN_SYS = "https://example.org/illustrative/hin-style"


def fetch_all(rt):
    url, out = f"{BASE}/{rt}?_count=200", []
    while url:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"Accept": "application/fhir+json"}), timeout=120) as r:
            page = json.load(r)
        out += [e["resource"] for e in page.get("entry", [])]
        url = next((l["url"] for l in page.get("link", []) if l["relation"] == "next"), None)
    return out


def main():
    orgs = {f"Organization/{o['id']}": next(i["value"] for i in o["identifier"] if i["system"] == HIN_SYS)
            for o in fetch_all("Organization")}
    encs = [e for e in fetch_all("Encounter")
            if any(c.get("code") == "first-visit" for t in e.get("type", []) for c in t.get("coding", []))]
    obs = {o["encounter"]["reference"]: o for o in fetch_all("Observation")}
    refs = {r["encounter"]["reference"] for r in fetch_all("ServiceRequest")}

    counts = {}
    for e in encs:
        fac = orgs[e["serviceProvider"]["reference"]]
        month = e["period"]["start"][:7].replace("-", "")
        c = counts.setdefault(f"{fac}|{month}", {"AMH_VISITS": 0, "AMH_SCREENED": 0, "AMH_POSITIVE": 0, "AMH_REFERRED": 0})
        c["AMH_VISITS"] += 1
        o = obs.get(f"Encounter/{e['id']}")
        if o:
            c["AMH_SCREENED"] += 1
            if any(x.get("code") == "positive" for x in o["valueCodeableConcept"]["coding"]):
                c["AMH_POSITIVE"] += 1
                if f"Encounter/{e['id']}" in refs:
                    c["AMH_REFERRED"] += 1
    counts = dict(sorted(counts.items()))
    expected = json.load(open(os.path.join(OUT, "expected_counts.json")))["counts"]

    ok = True
    for k in sorted(set(counts) | set(expected)):
        got, want = counts.get(k), expected.get(k)
        same = got == want
        rules = bool(got) and got["AMH_REFERRED"] <= got["AMH_POSITIVE"] <= got["AMH_SCREENED"] <= got["AMH_VISITS"]
        ok &= same and rules
        print(("OK " if same and rules else "BAD"), k, got if same else f"got {got}, expected {want}",
              "" if rules else "| validation rule broken")
    json.dump({"note": "SYNTHETIC. Counts derived from the FHIR server.", "counts": counts},
              open(os.path.join(OUT, "derived_counts.json"), "w"), indent=1)
    print("RESULT:", "pass: derived counts equal expected counts and all three rules hold" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
