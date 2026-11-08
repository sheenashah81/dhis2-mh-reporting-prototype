# Licence check

Each dataset is checked before any values are stored in this repository.

## Data in use (summary)

| Indicator | Published by | Licence | Status |
|---|---|---|---|
| Suicide mortality rate, SH.STA.SUIC.P5 | World Bank (original source: WHO Global Health Observatory) | CC BY 4.0, as listed by the World Bank | In use. Already held in the CAMH tracker repository (retrieved 2026-10-26) |
| Population ages 0-14, SP.POP.0014.TO | World Bank (source: UN Population Division) | CC BY 4.0 | In use. Already held in the CAMH tracker repository |
| Pregnant women receiving prenatal care (%), SH.STA.ANVC.ZS | World Bank (sources: UNICEF, DHS Program) | CC BY 4.0 | In use. 65 values for 7 countries retrieved 2026-11-05 (data/indicator_values_anc.csv) |

Every value is taken from the World Bank's published series under its CC BY 4.0 licence, with the original source credited. No data is downloaded from WHO or UNICEF directly, and the WHO and UNICEF names and logos are not used. The suicide mortality series is WHO-sourced but republished by the World Bank under CC BY 4.0; that listing is the licence relied on. Not used: the WHO GHO "at least four visits" indicator and the UNICEF Data Warehouse (details below).

## Detailed checks

| Dataset | Publisher | Licence | Checked | Status |
|---|---|---|---|---|
| Pregnant women receiving prenatal care (%), SH.STA.ANVC.ZS, 1984-2021 | World Bank (sources: UNICEF State of the World's Children and Childinfo; DHS Program) | CC BY 4.0, shown on https://data.worldbank.org/indicator/SH.STA.ANVC.ZS | 2026-11-05 | Confirmed; attribute World Bank, UNICEF and DHS Program |
| Antenatal care coverage, at least four visits (%) | WHO Global Health Observatory | Custom WHO terms for data compilations (https://www.who.int/about/policies/publishing/data-policy/terms-and-conditions): royalty-free use for public health purposes with attribution to WHO and the source countries; only minimal alteration of figures and tables allowed, anything further needs WHO's written authorisation; WHO name and emblem may not be used; no implied endorsement | 2026-11-05 | Read. Not used: loading values into DHIS2 and combining them with other data goes beyond minimal alteration |
| Antenatal care indicators | UNICEF Data Warehouse | Conflicting statements: the Resources page says CC BY 3.0 IGO, the homepage says CC BY-NC 3.0 IGO (reported by search; the site returned 403 to direct fetches) | 2026-11-05 | Unresolved. Not used until the statement is read directly in a browser |
| Adolescent fertility rate (births per 1,000 women ages 15-19), SP.ADO.TFRT | World Bank (source: UN Population Division, World Population Prospects) | CC BY-4.0, shown on https://data.worldbank.org/indicator/SP.ADO.TFRT (licence link https://datacatalog.worldbank.org/public-licenses#cc-by) | 2026-11-07 | Confirmed; attribute World Bank and UN Population Division |
| Births attended by skilled health staff (% of total), SH.STA.BRTC.ZS | World Bank (sources: UNICEF State of the World's Children and Childinfo; DHS Program) | CC BY-4.0, shown on https://data.worldbank.org/indicator/SH.STA.BRTC.ZS | 2026-11-07 | Confirmed; attribute World Bank, UNICEF and DHS Program |
| School enrollment, secondary (% gross), SE.SEC.ENRR | World Bank (source: UNESCO Institute for Statistics) | CC BY-4.0, shown on https://data.worldbank.org/indicator/SE.SEC.ENRR | 2026-11-07 | Confirmed; attribute World Bank and UNESCO Institute for Statistics |
| Sri Lanka Global School-based Student Health Survey 2016 microdata | WHO NCD Microdata Repository (producer: Epidemiology Unit, Colombo) | No open licence named; page footer "All Rights Reserved". Access conditions (https://extranet.who.int/ncdsmicrodata/index.php/catalog/648 and its get-microdata page): acknowledge the source; share planned publications with WHO before publication; offer co-authorship to the survey coordinator; non-commercial public health purposes only; not to be redistributed or sold without written agreement; aggregated reporting only; no re-identification; no linking of datasets | 2026-11-08 | Read. Not used: the conditions (pre-publication sharing, co-authorship offer, no redistribution) do not fit an open portfolio repository. No values stored |

Sri Lanka coverage checked through the World Bank API on 2026-11-07: SP.ADO.TFRT 65 values (1960-2024); SH.STA.ANVC.ZS 5 (1993-2016); SH.STA.BRTC.ZS 6 (1987-2016); SE.SEC.ENRR 34 (1970-2023). Licence confirmation applies to the World Bank listing; the original sources are credited, not downloaded directly.

Decision (2026-11-05): the antenatal care indicator comes from the World Bank series only (CC BY 4.0, confirmed). No WHO GHO or UNICEF values are stored. The suicide mortality and population 0-14 series are the World Bank series already confirmed in the CAMH tracker repository (see its `data/licence-check.md`).

Definition note: SH.STA.ANVC.ZS measures women attended at least once during pregnancy by skilled health personnel. It is not the "at least four visits" measure, and the two must not be mixed.
