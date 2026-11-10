#!/usr/bin/env python3
"""Generate SYNTHETIC adolescent mental health screening records as FHIR R4.

Nothing here is real. Every person, facility and clinician is invented, every
resource is tagged "synthetic", and identifiers deliberately do not follow the
real Personal Health Number or Health Institution Number formats.

Outputs (in data/synthetic/):
  bundle.json          one FHIR transaction bundle (PUT with fixed ids, so it can be re-loaded)
  expected_counts.json the four monthly counts per facility that the data was built to give

Run:  python3 scripts/generate_synthetic_fhir.py
Uses only the Python standard library. Same output on every run (fixed seed).
"""
import json
import os
import random
from datetime import date

SEED = 20261110
OUT = os.environ.get("SYNTHETIC_OUT") or os.path.join(os.path.dirname(__file__), "..", "data", "synthetic")

NS = "https://example.org/illustrative"          # illustrative namespace, not a real one
TAG = {"system": f"{NS}/data-status", "code": "synthetic", "display": "Synthetic test data"}
PHN_SYS = f"{NS}/phn-style"
HIN_SYS = f"{NS}/hin-style"
PROV_SYS = f"{NS}/provider-style"
SCREEN_SYS = f"{NS}/amh-screening"               # small illustrative code list
VISIT_SYS = f"{NS}/amh-visit-type"

FACILITIES = [("TESTFAC-A", "Synthetic Clinic A"),
              ("TESTFAC-B", "Synthetic Clinic B"),
              ("TESTFAC-C", "Synthetic Clinic C")]
MONTHS = [(2025, 10), (2025, 11), (2025, 12)]
PER_FACILITY_MONTH = 10                          # first visits per facility per month


def meta():
    return {"tag": [TAG]}


def put(resource):
    rt, rid = resource["resourceType"], resource["id"]
    return {"fullUrl": f"{rt}/{rid}", "resource": resource,
            "request": {"method": "PUT", "url": f"{rt}/{rid}"}}


def main():
    rng = random.Random(SEED)
    entries, expected = [], {}

    for i, (code, name) in enumerate(FACILITIES, 1):
        entries.append(put({"resourceType": "Organization", "id": f"syn-org-{i}", "meta": meta(),
                            "identifier": [{"system": HIN_SYS, "value": code}], "name": name, "active": True}))
        entries.append(put({"resourceType": "Practitioner", "id": f"syn-prac-{i}", "meta": meta(),
                            "identifier": [{"system": PROV_SYS, "value": f"TESTPRV-{i:03d}"}],
                            "name": [{"family": f"Clinician{i}", "given": ["Synthetic"]}]}))

    n = 0
    for fi, (fcode, _) in enumerate(FACILITIES, 1):
        for (yr, mo) in MONTHS:
            key = f"{fcode}|{yr}{mo:02d}"
            visits = screened = positive = referred = 0
            for _ in range(PER_FACILITY_MONTH):
                n += 1
                dom = rng.randint(1, 27)
                visit_day = date(yr, mo, dom)
                while True:                                  # birth date giving an age of 10-19 at the visit
                    birth = date(yr - rng.randint(10, 20), rng.randint(1, 12), rng.randint(1, 28))
                    years = visit_day.year - birth.year - ((visit_day.month, visit_day.day) < (birth.month, birth.day))
                    if 10 <= years <= 19:
                        break
                pid, eid = f"syn-pat-{n:04d}", f"syn-enc-{n:04d}"
                entries.append(put({"resourceType": "Patient", "id": pid, "meta": meta(),
                                    "identifier": [{"system": PHN_SYS, "value": f"TEST-PHN-{n:04d}"}],
                                    "gender": rng.choice(["female", "male"]),
                                    "birthDate": birth.isoformat()}))
                entries.append(put({"resourceType": "Encounter", "id": eid, "meta": meta(),
                                    "status": "finished",
                                    "class": {"system": "http://terminology.hl7.org/CodeSystem/v3-ActCode", "code": "AMB"},
                                    "type": [{"coding": [{"system": VISIT_SYS, "code": "first-visit"}]}],
                                    "subject": {"reference": f"Patient/{pid}"},
                                    "participant": [{"individual": {"reference": f"Practitioner/syn-prac-{fi}"}}],
                                    "period": {"start": visit_day.isoformat()},
                                    "serviceProvider": {"reference": f"Organization/syn-org-{fi}"}}))
                visits += 1
                if rng.random() < 0.8:                       # screened
                    screened += 1
                    pos = rng.random() < 0.3                 # screens positive
                    entries.append(put({"resourceType": "Observation", "id": f"syn-obs-{n:04d}", "meta": meta(),
                                        "status": "final",
                                        "category": [{"coding": [{"system": "http://terminology.hl7.org/CodeSystem/observation-category", "code": "survey"}]}],
                                        "code": {"coding": [{"system": SCREEN_SYS, "code": "screening-result", "display": "Illustrative screening result"}]},
                                        "subject": {"reference": f"Patient/{pid}"},
                                        "encounter": {"reference": f"Encounter/{eid}"},
                                        "performer": [{"reference": f"Practitioner/syn-prac-{fi}"}],
                                        "effectiveDateTime": visit_day.isoformat(),
                                        "valueCodeableConcept": {"coding": [{"system": SCREEN_SYS, "code": "positive" if pos else "negative"}]}}))
                    if pos:
                        positive += 1
                        if rng.random() < 0.8:               # referred
                            referred += 1
                            entries.append(put({"resourceType": "ServiceRequest", "id": f"syn-ref-{n:04d}", "meta": meta(),
                                                "status": "active", "intent": "order",
                                                "code": {"coding": [{"system": SCREEN_SYS, "code": "referral", "display": "Illustrative referral"}]},
                                                "subject": {"reference": f"Patient/{pid}"},
                                                "encounter": {"reference": f"Encounter/{eid}"},
                                                "authoredOn": visit_day.isoformat(),
                                                "reasonReference": [{"reference": f"Observation/syn-obs-{n:04d}"}]}))
            assert referred <= positive <= screened <= visits
            expected[key] = {"AMH_VISITS": visits, "AMH_SCREENED": screened,
                             "AMH_POSITIVE": positive, "AMH_REFERRED": referred}

    os.makedirs(OUT, exist_ok=True)
    bundle = {"resourceType": "Bundle", "type": "transaction", "meta": meta(), "entry": entries}
    with open(os.path.join(OUT, "bundle.json"), "w") as f:
        json.dump(bundle, f, indent=1)
    with open(os.path.join(OUT, "expected_counts.json"), "w") as f:
        json.dump({"note": "SYNTHETIC. Counts the generated data was built to give, keyed facility|yyyymm.",
                   "counts": expected}, f, indent=1)
    print(f"{n} patients, {len(entries)} resources, {len(expected)} facility-months")
    for k, v in expected.items():
        print(k, v)


if __name__ == "__main__":
    main()
