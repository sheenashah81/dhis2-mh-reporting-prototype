# Progress log

| Date | Step | Verified by | Next |
|---|---|---|---|
| 2026-11-05 | Project created: folder, README, CLAUDE.md, git | `git log` | Explore the DHIS2 demo and note the version |
| 2026-11-05 | Demo explored: DHIS2 2.43.2.1 (Sierra Leone demo, play.im.dhis2.org/stable-2-43-2-1); Data Visualizer, Dashboard and Maintenance apps open | Screenshot | Review organisation unit levels and existing data elements |
| 2026-11-05 | Data approach set to real open indicators; antenatal care licence check recorded (World Bank confirmed, WHO and UNICEF unconfirmed) | data/licence-check.md | Confirm WHO terms; choose indicators; design organisation units |
| 2026-11-05 | WHO GHO terms read (not used) and UNICEF statements found conflicting (not used); antenatal care indicator fixed to the World Bank series | data/licence-check.md | Choose final indicator list; design organisation units |
| 2026-11-05 | Licence position clarified: all three indicators come from World Bank series under CC BY 4.0; WHO GHO and UNICEF direct downloads not used. ANC availability checked (7 of 8 countries; none for UK). System design v0.1 written: indicators, 2-level organisation unit hierarchy, data set, clinic form design | data/licence-check.md, docs/system-design.md | Retrieve ANC values; start local DHIS2 |
| 2026-11-05 | Antenatal care values retrieved from the World Bank API: 65 values, 7 countries (BGD 14, COL 9, JOR 6, KEN 10, NGA 11, PHL 9, ZAF 6), none for GBR; all between 0 and 100; spot check of Kenya 2014 and 2015 matches an independent call | scripts/fetch_anc_values.py, data/indicator_values.csv | Start local DHIS2; load values |
| 2026-11-05 | Local DHIS2 2.43.2.1 running in Docker at localhost:8080 (empty database; version and 0 org units confirmed via API) | docs/local-setup.md | Create the organisation units and data elements; load values |
| 2026-11-05 | Organisation units (1 root, 8 countries), 3 data elements, 1 yearly data set and 449 values created in local DHIS2 by script; counts match the CSV files; metadata exported to data/dhis2-metadata.json | scripts/verify_dhis2.py | Analytics tables, dashboard, roles and validation rules |
| 2026-11-05 | Build sequence written down for rebuilding and for the case study | docs/build-sequence.md | Analytics tables and dashboard |
| 2026-11-05 | Analytics tables generated; yearly queries verified against the source values; fix recorded (data output period types) | docs/local-setup.md | Build the dashboard |
| 2026-11-05 | Dashboard built by script (3 visualisations and a sources text); analytics row counts 65, 176, 48 match the data. Map not built: no boundary geometry | scripts/build_dashboard.py | Review on screen; geometry for the map; roles and validation rules |
| 2026-11-05 | Dashboard fixed: layout was empty (used columns/rows instead of columnDimensions/rowDimensions/filterDimensions), which gave "A end date was not specified"; layouts now saved (verified by API); on-screen check by the author pending | scripts/build_dashboard.py | Author reloads the dashboard |
| 2026-11-05 | Dashboard confirmed rendering on screen by the author (screenshot). Line chart value labels switched off to remove overlap | screenshot, scripts/build_dashboard.py | Boundaries and map; roles and validation rules; M&E framework |
