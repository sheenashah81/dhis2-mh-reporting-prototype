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

Decision (2026-11-05): the antenatal care indicator comes from the World Bank series only (CC BY 4.0, confirmed). No WHO GHO or UNICEF values are stored. The suicide mortality and population 0-14 series are the World Bank series already confirmed in the CAMH tracker repository (see its `data/licence-check.md`).

Definition note: SH.STA.ANVC.ZS measures women attended at least once during pregnancy by skilled health personnel. It is not the "at least four visits" measure, and the two must not be mixed.
