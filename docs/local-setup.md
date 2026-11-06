# Local DHIS2 setup

DHIS2 2.43.2.1 (the same version as the public demo) runs in Docker on the author's Mac, bound to 127.0.0.1 only.

## Start, stop, reset
| Action | Command (run in the project folder) |
|---|---|
| First start (creates a random database password in the git-ignored `.env` and `dhis.conf`) | `./scripts/setup_local.sh` |
| Stop | `docker compose stop` |
| Start again | `docker compose start` |
| Remove everything, including the database | `docker compose down -v` |

Open http://localhost:8080. A new DHIS2 database starts with the built-in `admin` user and its default password; change that password on first use. The instance is reachable from this computer only.

## Images
- `dhis2/core:2.43.2.1` (official).
- `imresamu/postgis:16-3.4` (community multi-architecture PostGIS build, used because the official image has no Apple silicon version). It holds only the local database.

## Verified 2026-11-05
Version 2.43.2.1 reported by `/api/system/info`; 0 organisation units (empty database, so the Sierra Leone training data is not present).

## Build and verify
| Step | Command |
|---|---|
| Create organisation units, data elements and the data set, and load the values | `python3 scripts/build_dhis2.py` |
| Check DHIS2 against the CSV files and export the metadata to `data/dhis2-metadata.json` | `python3 scripts/verify_dhis2.py` |

Both scripts are safe to re-run: items carry fixed identifiers derived from their codes, so a re-run updates in place. Set `DHIS2_PASSWORD` if the admin password has been changed.

Verified 2026-11-05: 1 root and 8 country organisation units, 3 data elements, 1 yearly data set, 449 values (prenatal care 65, suicide mortality 176, population 0-14 208), matching the CSV files exactly.

## Analytics tables
A new DHIS2 database has no "data output period types" set, so analytics queries by year fail with `column ax.yearly does not exist` and return no rows. `scripts/build_dhis2.py` adds Yearly to that setting (`POST /api/configuration/dataOutputPeriodTypes`) and regenerates the analytics tables. Verified 2026-11-05: Kenya prenatal care 2014, 2015 and 2020 return 95.5, 93.7 and 92.8; the 2018 values for Nigeria, Jordan and Bangladesh return 67, 97.6 and 81.9, as in the source CSV.

## Finding apps
The nine-dot menu in DHIS2 2.43 is a search box that lists only eight "Top apps". Choose **Browse apps** or type the app name. Direct addresses: `/apps/data-visualizer`, `/apps/maintenance`, `/apps/metadata-management`, `/apps/data-administration`, `/apps/maps`, `/apps/dashboard`.

## User organisation units
A new database's `admin` user has no organisation unit, so an app that starts from "user organisation unit" fails with "Organisation unit or organisation unit level is not valid". `scripts/build_dhis2.py` assigns the root unit to the user (data capture and data view). Seen and fixed 2026-11-06.
