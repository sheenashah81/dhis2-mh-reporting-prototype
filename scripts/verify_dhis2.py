"""Check the local DHIS2 against the CSV files and export the metadata to data/dhis2-metadata.json."""
import base64
import collections
import csv
import json
import os
import urllib.request
from pathlib import Path

BASE = os.environ.get("DHIS2_URL", "http://localhost:8080")
AUTH = base64.b64encode(
    f"{os.environ.get('DHIS2_USER', 'admin')}:{os.environ.get('DHIS2_PASSWORD', 'district')}".encode()
).decode()
DATA = Path(__file__).resolve().parent.parent / "data"


def get(path):
    request = urllib.request.Request(BASE + path, headers={"Authorization": "Basic " + AUTH})
    with urllib.request.urlopen(request, timeout=120) as response:
        return json.load(response)


units = get("/api/organisationUnits?paging=false&fields=code,name,level,parent[code]&order=level")["organisationUnits"]
for unit in units:
    print(unit["level"], unit["code"], unit["name"], unit.get("parent", {}).get("code", "-"))
# earlier build: 1 root + 8 countries. Sri Lanka case adds LKA (level 2) and 3 synthetic clinics (level 3).
levels = collections.Counter(u["level"] for u in units)
assert len(units) == 13 and levels == {1: 1, 2: 9, 3: 3}, f"unexpected organisation units: {dict(levels)}"
assert {u["code"] for u in units if u["level"] == 3} == {"TESTFAC-A", "TESTFAC-B", "TESTFAC-C"}

data_set = get("/api/dataSets?filter=code:eq:OPEN_INDICATORS_ANNUAL&fields=id")["dataSets"][0]["id"]
root = get("/api/organisationUnits?filter=code:eq:OID&fields=id")["organisationUnits"][0]["id"]
stored = get(
    f"/api/dataValueSets.json?dataSet={data_set}&orgUnit={root}&children=true"
    "&startDate=1980-01-01&endDate=2030-12-31&dataElementIdScheme=CODE&orgUnitIdScheme=CODE"
)["dataValues"]
in_dhis2 = collections.Counter(v["dataElement"] for v in stored)

expected = collections.Counter()
for name in ("indicator_values_anc.csv", "indicator_values_context.csv"):
    with (DATA / name).open(encoding="utf-8") as f:
        expected.update(row["indicator_code"] for row in csv.DictReader(f))
print("in DHIS2:", dict(in_dhis2))
print("in CSV:  ", dict(expected))
assert in_dhis2 == expected, "value counts differ"

# Sri Lanka case: form elements, data set and validation rules must exist before export
amh_elements = {d["code"] for d in get("/api/dataElements?filter=code:like:AMH_&fields=code&paging=false")["dataElements"]}
assert amh_elements == {"AMH_VISITS", "AMH_SCREENED", "AMH_POSITIVE", "AMH_REFERRED"}, amh_elements
assert [d["code"] for d in get("/api/dataSets?filter=code:eq:AMH_MONTHLY&fields=code")["dataSets"]] == ["AMH_MONTHLY"]
amh_rules = {r["code"] for r in get("/api/validationRules?fields=code&paging=false")["validationRules"]}
assert amh_rules == {"AMH_VR1", "AMH_VR2", "AMH_VR3"}, amh_rules
print("AMH form elements, data set and 3 validation rules present")

metadata = get("/api/metadata.json?organisationUnits=true&dataElements=true&dataSets=true&validationRules=true&visualizations=true&dashboards=true&skipSharing=true")
metadata.pop("system", None)


def strip_users(node):
    """Drop who-created and timestamp fields so the export is stable and holds no user data."""
    if isinstance(node, dict):
        for key in ("createdBy", "lastUpdatedBy", "created", "lastUpdated"):
            node.pop(key, None)
        for value in node.values():
            strip_users(value)
    elif isinstance(node, list):
        for value in node:
            strip_users(value)
        # DHIS2 returns lists in no fixed order; sort so the exported file is identical on every run
        if node and all(isinstance(v, dict) for v in node):
            node.sort(key=lambda v: (str(v.get("code", "")), str(v.get("id", "")), json.dumps(v, sort_keys=True)))


strip_users(metadata)
(DATA / "dhis2-metadata.json").write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n", encoding="utf-8")
print("metadata exported:", {k: len(v) for k, v in metadata.items() if isinstance(v, list)})
