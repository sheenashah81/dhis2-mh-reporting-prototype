"""Create the three visualisations and the dashboard in the local DHIS2.

Run after build_dhis2.py. Safe to re-run: items carry fixed identifiers derived
from their names, so a re-run updates in place.
"""
import base64
import hashlib
import json
import os
import urllib.request

BASE = os.environ.get("DHIS2_URL", "http://localhost:8080")
AUTH = base64.b64encode(
    f"{os.environ.get('DHIS2_USER', 'admin')}:{os.environ.get('DHIS2_PASSWORD', 'district')}".encode()
).decode()

COUNTRIES = ["KEN", "NGA", "ZAF", "BGD", "PHL", "COL", "JOR", "GBR"]
SHARING = {"public": "rwrw----"}


def uid(code):
    return "x" + hashlib.sha1(code.encode()).hexdigest()[:10]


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
        raise SystemExit(f"{method} {path} failed: {error.code} {error.read().decode()[:2500]}")


def visualization(code, name, kind, element, periods, columns, rows, filters, **extra):
    return {
        "id": uid(code), "code": code, "name": name, "type": kind, "sharing": SHARING,
        "dataDimensionItems": [{"dataDimensionItemType": "DATA_ELEMENT",
                                "dataElement": {"id": uid(element)}}],
        "organisationUnits": [{"id": uid(c)} for c in COUNTRIES],
        "periods": [{"id": str(p)} for p in periods],
        "columns": [{"dimension": d} for d in columns],
        "rows": [{"dimension": d} for d in rows],
        "filters": [{"dimension": d} for d in filters],
        "showData": True, "hideEmptyRows": True, "legend": {"showKey": False},
        **extra,
    }


NOTE = (
    "Sources: World Bank series under CC BY 4.0. Prenatal care: pregnant women attended at least once by "
    "skilled health personnel (original sources UNICEF State of the World's Children and Childinfo, and the "
    "DHS Program). Suicide mortality: crude rate for all ages, from the WHO Global Health Observatory via the "
    "World Bank; it is mental health context, not a perinatal measure. Population 0-14: UN Population Division "
    "via the World Bank. Prenatal care values are household survey estimates, so they exist only for survey "
    "years; the United Kingdom has no survey series and shows no data. Independent portfolio prototype with "
    "open country-level data; not affiliated with WHO, UNICEF or the DHIS2 team."
)


def main():
    visuals = [
        visualization(
            "VIZ_SUICIDE_LINE", "Suicide mortality rate per 100,000, 2000-2021", "LINE",
            "SH.STA.SUIC.P5", range(2000, 2022), ["ou"], ["pe"], ["dx"]),
        visualization(
            "VIZ_PRENATAL_TABLE", "Prenatal care coverage (%) by survey year", "PIVOT_TABLE",
            "SH.STA.ANVC.ZS", range(1984, 2022), ["pe"], ["ou"], ["dx"], hideEmptyColumns=True),
        visualization(
            "VIZ_POP_TABLE", "Population ages 0-14, selected years", "PIVOT_TABLE",
            "SP.POP.0014.TO", [2000, 2005, 2010, 2015, 2020, 2025], ["pe"], ["ou"], ["dx"]),
    ]
    for item in visuals:
        print(item["name"], call("POST", "/api/metadata", {"visualizations": [item]})["status"])

    dashboard = {
        "id": uid("DASH_OPEN_INDICATORS"), "code": "DASH_OPEN_INDICATORS",
        "name": "Open indicators: prenatal care and mental health context", "sharing": SHARING,
        "dashboardItems": [
            {"type": "VISUALIZATION", "visualization": {"id": uid("VIZ_PRENATAL_TABLE")},
             "x": 0, "y": 0, "width": 60, "height": 20},
            {"type": "VISUALIZATION", "visualization": {"id": uid("VIZ_SUICIDE_LINE")},
             "x": 0, "y": 20, "width": 30, "height": 20},
            {"type": "VISUALIZATION", "visualization": {"id": uid("VIZ_POP_TABLE")},
             "x": 30, "y": 20, "width": 30, "height": 20},
            {"type": "TEXT", "text": NOTE, "x": 0, "y": 40, "width": 60, "height": 10},
        ],
    }
    print("dashboard", call("POST", "/api/metadata", {"dashboards": [dashboard]})["status"])
    print("open: " + BASE + "/apps/dashboard#/" + uid("DASH_OPEN_INDICATORS"))


main()
