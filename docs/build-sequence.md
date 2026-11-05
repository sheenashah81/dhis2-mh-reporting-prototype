# Build sequence

The order in which this prototype is built, with the file that records each step. To rebuild on a new machine, follow steps 6 to 8.

| # | Step | Result | Recorded in |
|---|---|---|---|
| 1 | Create the project folder, `CLAUDE.md`, README and a local git repository | Project rules and structure | `CLAUDE.md`, `README.md` |
| 2 | Explore the public DHIS2 demo (play.dhis2.org) and note the version | DHIS2 2.43.2.1; Data Visualizer, Dashboard and Maintenance apps checked | `docs/progress-log.md` |
| 3 | Decide the data approach: real open country-level indicators, each with a recorded licence | Data approach section | `CLAUDE.md` |
| 4 | Check licences before storing any value | World Bank CC BY 4.0 confirmed; WHO GHO and UNICEF Data Warehouse not used | `data/licence-check.md` |
| 5 | Choose the indicators and design the system | 3 indicators, 2-level organisation unit hierarchy, one yearly data set, clinic form (design only) | `docs/system-design.md` |
| 6 | Retrieve the antenatal care values from the World Bank API | 65 values, 7 countries | `scripts/fetch_anc_values.py`, `data/indicator_values_anc.csv` |
| 7 | Run DHIS2 locally in Docker | DHIS2 2.43.2.1 at http://localhost:8080 with an empty database | `docker-compose.yml`, `docs/local-setup.md` |
| 8 | Create organisation units, data elements and the data set, then load all values | 9 organisation units, 3 data elements, 1 data set, 449 values | `scripts/build_dhis2.py` |
| 9 | Verify against the CSV files and export the metadata | Counts match; metadata exported | `scripts/verify_dhis2.py`, `data/dhis2-metadata.json` |
| 10 | Include Yearly in the data output period types, then generate the analytics tables | Charts, maps and tables can read the values; Kenya prenatal care 2014, 2015 and 2020 return 95.5, 93.7 and 92.8, matching the source | `scripts/build_dhis2.py` (final step) |

| 11 | Create three visualisations and the dashboard | Dashboard "Open indicators: prenatal care and mental health context": prenatal care table by survey year, suicide mortality line chart, population table, sources and limits text. Analytics rows returned: 65, 176 and 48, matching the data | `scripts/build_dashboard.py` |

## Still to build
11. Map of prenatal care coverage: needs country boundaries (Natural Earth, public domain) loaded as geometry; the organisation units currently hold none.
12. User roles and validation rules for the clinic form design.
13. Monitoring and evaluation framework for the tool (`docs/me-framework.md`).
14. Data exchange script and case study PDF.

## The same work by hand (organisation units)
The script in step 8 does this in seconds. Doing it by hand in the Maintenance app is the same sequence:
1. Create the root unit "Open indicators demonstration" (code OID) with an opening date of 1 January 1900.
2. Create each country (name, short name, ISO code, the same opening date) with the root as its parent.
3. Create the three data elements, then the data set, and assign the data set to the eight countries.
4. Enter or import the values.
