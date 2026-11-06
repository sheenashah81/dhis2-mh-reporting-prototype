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
assert len(units) == 9 and [u["level"] for u in units].count(2) == 8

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

metadata = get("/api/metadata.json?organisationUnits=true&dataElements=true&dataSets=true&visualizations=true&dashboards=true&skipSharing=true")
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


strip_users(metadata)
(DATA / "dhis2-metadata.json").write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n", encoding="utf-8")
print("metadata exported:", {k: len(v) for k, v in metadata.items() if isinstance(v, list)})
