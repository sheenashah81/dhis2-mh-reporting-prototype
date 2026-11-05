"""Retrieve antenatal care coverage (World Bank SH.STA.ANVC.ZS) for the eight countries.

Writes data/indicator_values_anc.csv in the same column layout as the CAMH tracker
repository. Re-running refreshes the file and the retrieved_on date.
"""
import csv
import json
import urllib.request
from datetime import date
from pathlib import Path

CODE = "SH.STA.ANVC.ZS"
COUNTRIES = ["KEN", "NGA", "ZAF", "BGD", "PHL", "COL", "JOR", "GBR"]
URL = (
    "https://api.worldbank.org/v2/country/" + ";".join(COUNTRIES)
    + f"/indicator/{CODE}?format=json&per_page=2000&date=1984:2021"
)
SOURCE_NAME = (
    "The World Bank: Pregnant women receiving prenatal care (%): "
    "UNICEF, State of the World's Children and Childinfo; "
    "Demographic and Health Surveys (DHS) Program"
)
SOURCE_URL = f"https://data.worldbank.org/indicator/{CODE}"
OUT = Path(__file__).resolve().parent.parent / "data" / "indicator_values_anc.csv"

with urllib.request.urlopen(URL, timeout=60) as response:
    meta, rows = json.load(response)

retrieved = date.today().isoformat()
values = sorted(
    (r["countryiso3code"], int(r["date"]), r["value"])
    for r in rows
    if r["value"] is not None
)

with OUT.open("w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "indicator_code", "country_iso3", "year", "value", "sex", "notes",
        "source_name", "source_url", "licence", "retrieved_on", "is_illustrative",
    ])
    for iso3, year, value in values:
        writer.writerow([
            CODE, iso3, year, value, "Total",
            "Household survey estimate; women attended at least once by skilled health personnel",
            SOURCE_NAME, SOURCE_URL, "CC BY 4.0", retrieved, "false",
        ])

print(f"{len(values)} values written to {OUT}")
print(f"World Bank source last updated: {meta['lastupdated']}")
