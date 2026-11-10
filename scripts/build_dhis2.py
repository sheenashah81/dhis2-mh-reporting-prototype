"""Create the organisation units, data elements and data set in a local DHIS2,
then load the indicator values from CSV. Safe to re-run: items are matched by code.

Environment: DHIS2_URL (default http://localhost:8080), DHIS2_USER (default admin),
DHIS2_PASSWORD (default: the standard first-start password of a new DHIS2).
"""
import base64
import csv
import hashlib
import json
import os
import time
import urllib.request
from pathlib import Path

BASE = os.environ.get("DHIS2_URL", "http://localhost:8080")
AUTH = base64.b64encode(
    f"{os.environ.get('DHIS2_USER', 'admin')}:{os.environ.get('DHIS2_PASSWORD', 'district')}".encode()
).decode()
DATA = Path(__file__).resolve().parent.parent / "data"
OPENING = "1900-01-01T00:00:00.000"

COUNTRIES = [
    ("KEN", "Kenya"), ("NGA", "Nigeria"), ("ZAF", "South Africa"), ("BGD", "Bangladesh"),
    ("PHL", "Philippines"), ("COL", "Colombia"), ("JOR", "Jordan"), ("GBR", "United Kingdom"),
]
ELEMENTS = [
    ("SH.STA.ANVC.ZS", "Pregnant women receiving prenatal care (%)", "Prenatal care (%)",
     "PERCENTAGE", "AVERAGE"),
    ("SH.STA.SUIC.P5", "Suicide mortality rate (per 100,000 population)", "Suicide rate",
     "NUMBER", "AVERAGE"),
    ("SP.POP.0014.TO", "Population ages 0-14, total", "Population 0-14",
     "INTEGER_ZERO_OR_POSITIVE", "SUM"),
]


def call(method, path, body=None):
    request = urllib.request.Request(
        BASE + path, method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Authorization": "Basic " + AUTH, "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            text = response.read().decode()
            return json.loads(text) if text.strip() else {}
    except urllib.error.HTTPError as error:
        raise SystemExit(f"{method} {path} failed: {error.code} {error.read().decode()[:1500]}")


def default_combo():
    combos = call("GET", "/api/categoryCombos?filter=name:eq:default&fields=id")
    return combos["categoryCombos"][0]["id"]


def uid(code):
    """Fixed 11-character DHIS2 identifier derived from a code, so re-runs update in place."""
    return "x" + hashlib.sha1(code.encode()).hexdigest()[:10]


def main():
    combo = default_combo()
    sharing = {"public": "rwrw----"}
    country_codes = {iso for iso, _ in COUNTRIES}

    org_units = [{"id": uid("OID"), "code": "OID", "name": "Open indicators demonstration",
                  "shortName": "Open indicators", "openingDate": OPENING}]
    org_units += [
        {"id": uid(iso), "code": iso, "name": name, "shortName": name[:50], "openingDate": OPENING,
         "parent": {"id": uid("OID")}}
        for iso, name in COUNTRIES
    ]
    data_elements = [
        {"id": uid(code), "code": code, "name": name, "shortName": short, "valueType": vtype,
         "aggregationType": agg, "domainType": "AGGREGATE", "categoryCombo": {"id": combo},
         "sharing": sharing}
        for code, name, short, vtype, agg in ELEMENTS
    ]
    data_set = {
        "id": uid("OPEN_INDICATORS_ANNUAL"), "code": "OPEN_INDICATORS_ANNUAL",
        "name": "Open indicators (annual)", "shortName": "Open indicators",
        "periodType": "Yearly", "categoryCombo": {"id": combo}, "sharing": sharing,
        "dataSetElements": [{"dataElement": {"id": uid(code)}} for code, *_ in ELEMENTS],
        "organisationUnits": [{"id": uid(iso)} for iso in sorted(country_codes)],
    }
    result = call("POST", "/api/metadata", {"organisationUnits": org_units})
    print("organisation units:", result["status"])
    result = call("POST", "/api/metadata", {"dataElements": data_elements})
    print("data elements:", result["status"])
    result = call("POST", "/api/metadata", {"dataSets": [data_set]})
    print("data set:", result["status"])

    values = []
    for name in ("indicator_values_anc.csv", "indicator_values_context.csv"):
        with (DATA / name).open(encoding="utf-8") as f:
            for row in csv.DictReader(f):
                values.append({"dataElement": row["indicator_code"], "orgUnit": row["country_iso3"],
                               "period": row["year"], "value": row["value"]})
    result = call("POST", "/api/dataValueSets?dataElementIdScheme=CODE&orgUnitIdScheme=CODE",
                  {"dataValues": values})
    print("values:", result["response"]["status"], result["response"]["importCount"])


def build_analytics():
    """Tell DHIS2 to include Yearly and Monthly columns in its analytics tables, then rebuild them.

    A new DHIS2 database has no 'data output period types' set, so queries by year
    fail until Yearly is added. This is a system setting, not data.
    """
    call("POST", "/api/configuration/dataOutputPeriodTypes", [{"name": "Yearly"}, {"name": "Monthly"}])
    job = call("POST", "/api/resourceTables/analytics")["response"]
    for _ in range(90):
        time.sleep(4)
        status = call("GET", "/api/system/tasks/ANALYTICS_TABLE/" + job["id"])
        if status and status[0].get("completed"):
            print("analytics:", status[0]["message"])
            return
    raise SystemExit("analytics tables did not finish in time")


def assign_user_org_units():
    """Give the current user the root unit, so the apps' default 'user organisation unit' is valid."""
    user = call("GET", "/api/me?fields=id")["id"]
    root = [{"id": uid("OID")}]
    request = urllib.request.Request(
        f"{BASE}/api/users/{user}", method="PATCH",
        data=json.dumps([
            {"op": "add", "path": "/organisationUnits", "value": root},
            {"op": "add", "path": "/dataViewOrganisationUnits", "value": root},
        ]).encode(),
        headers={"Authorization": "Basic " + AUTH, "Content-Type": "application/json-patch+json"},
    )
    urllib.request.urlopen(request, timeout=60).read()
    print("user organisation units: root assigned")


main()
assign_user_org_units()
build_analytics()
