# Workflow: open indicators in DHIS2

A repeatable method for taking real, openly licensed indicators from source to a working DHIS2 dashboard. Each phase has a purpose, an output and a check. To reuse it for another topic, keep the phases and replace the indicators, countries and data set. The step-by-step record for this project is in `docs/build-sequence.md`.

| Phase | Purpose | Output | Check before moving on |
|---|---|---|---|
| 1. Frame | Set scope, ground rules and what will not be claimed | `CLAUDE.md`, `README.md`, local git repository | Rules state what is real, illustrative and simulated |
| 2. Explore | Learn the platform and fix the version | Version noted (DHIS2 2.43.2.1); apps checked | Version recorded in `docs/progress-log.md` |
| 3. Source and licence | Decide which data may be used | `data/licence-check.md` | Licence confirmed and recorded for every series; unclear sources excluded |
| 4. Design | Define the structure before building | `docs/system-design.md`: organisation unit hierarchy, data elements, data set, indicators | Every indicator maps to a source and a data element |
| 5. Acquire | Retrieve values with a script, not by hand | `scripts/fetch_anc_values.py`, CSV files in `data/` | Row counts and a spot check against an independent call |
| 6. Platform | Run DHIS2 locally so it can be rebuilt | `docker-compose.yml`, `docs/local-setup.md` | Version and empty-database state confirmed through the API |
| 7. Configure | Create organisation units, data elements, data set and load values by script | `scripts/build_dhis2.py` | Script is re-runnable; counts match the CSV files |
| 8. Verify | Prove the load is complete and correct | `scripts/verify_dhis2.py`, `data/dhis2-metadata.json` | Counts match; metadata exported |
| 9. Analytics | Make values readable by charts, maps and tables | Analytics tables generated; Yearly set as a data output period type | A query for a known value returns it (Kenya 2014: 95.5) |
| 10. Present | Build visualisations and the dashboard | `scripts/build_dashboard.py` | Dashboard renders on screen; row counts match the data |
| 11. Hands-on build | Build a chart in the Data Visualizer and save it | Saved visualisation "Prenatal care: Kenya and Nigeria", checked through the API | Values on the chart match the source CSV; layout confirmed by the API (series, category, filter) |
| 11b. Export | Re-export metadata after any hand-built change so it is not only in the live database | `data/dhis2-metadata.json` via `scripts/verify_dhis2.py` | Export lists every visualisation and dashboard item |
| 12. Record | Keep the build reproducible and honest | `docs/progress-log.md`, `docs/build-sequence.md`, `evidence/` | Each step has what was built, how it was verified and what is next |

## Building a chart by hand (phase 11)
1. Open the Data Visualizer at `/apps/data-visualizer`.
2. **Data**: select one data element.
3. **Period**: choose Fixed periods, Yearly, and remove any default relative periods.
4. **Organisation unit**: untick "User organisation unit" and the root; tick only the countries.
5. **Layout**: put Organisation unit in Columns (series) and Period in Rows. A dimension left in Filter is merged into one combined number.
6. Choose the chart type, then **File > Save** so it is no longer "Unsaved visualization".
7. Verify the saved chart through the API against the source values.

## Chart type changes the layout
Choosing a chart type resets the layout. A line chart uses **Series** (one line each), **Category** (the bottom axis) and **Filter** (merged into one value). For one line per country over time:
- Series: Organisation unit
- Category: Period
- Filter: Data

After switching type, always check where each dimension landed, then click **Update**; the chart on screen is stale until you do. Switching to Line moves Organisation unit back to Filter even if it was in Columns, so redo the layout after the switch. The move options are named for the current type: Columns and Rows in a pivot table, Series and Category in a line chart.

A sign that Organisation unit is still in Filter: a single line whose values are averages of the countries (for example 78.15 = (93.7 + 62.6) / 2 for 2015).

## Rules for every edit in the Data Visualizer
- Nothing redraws until **Update** is clicked. Click it after every change, and check the chart against the expected values before the next change.
- Moving Organisation unit to Series moves Data to Filter automatically.
- A chart follows the order in which periods were selected. Add years one at a time, oldest first, to get a left-to-right timeline; the select-all arrow adds them in the list's own order (newest first).
- A chart marked **Edited** has unsaved changes. Use **File > Save** to overwrite it; **Save as** creates a copy.

## Lessons recorded
- Check which years each series actually has before choosing periods. The prenatal care series comes from household surveys: Kenya and Nigeria share only 2003, 2010 and 2015, so those are the comparison years.
- Organisation units in Filter are aggregated together; units in Columns or Rows are shown separately.
- Aggregates at the root unit combine all countries and must not be read as a country figure.
- Analytics tables must be regenerated, with Yearly included in the output period types, before any chart returns data.
