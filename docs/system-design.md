# System design (v0.1, 2026-11-05)

Design for a DHIS2 configuration that holds real open indicators for eight countries and shows how a perinatal mental health clinic reporting form would attach to it. Independent portfolio prototype; not affiliated with WHO, UNICEF, the DHIS2 team or any ministry of health.

## Purpose
Demonstrate platform configuration (organisation units, data elements, data sets, indicators, roles, validation, dashboard), data exchange through the DHIS2 Web API, and monitoring and evaluation of a digital intervention. The topic joins two areas: antenatal care and perinatal mental health.

## Final indicator list
| # | Indicator | Code | Unit | Years | Countries with data | Licence | Role in the system |
|---|---|---|---|---|---|---|---|
| 1 | Pregnant women receiving prenatal care (%) | SH.STA.ANVC.ZS | % | survey years, 1984-2021 | 7 of 8 (none for the United Kingdom, which has no survey series) | CC BY 4.0 | The service reached by the clinic form: antenatal care coverage |
| 2 | Suicide mortality rate (per 100,000) | SH.STA.SUIC.P5 | per 100,000 | 2000-2021 | 8 of 8 | CC BY 4.0 | Mental health context. Crude all-ages rate, not a perinatal or child measure |
| 3 | Population ages 0-14, total | SP.POP.0014.TO | people | 2000-2025 | 8 of 8 | CC BY 4.0 | Population context |

Availability for indicator 1 was checked against the World Bank API on 2026-11-05 (last updated by the World Bank 2026-10-08). Values are sparse because they come from household surveys, so charts show points, not a continuous line. The statement for the United Kingdom is "no survey data", never zero.

No indicator measures perinatal depression, because no open country series exists. The system makes that gap visible and the clinic form design (below) shows how routine reporting would close it.

## Organisation unit hierarchy
| Level | Name | Units | Code |
|---|---|---|---|
| 1 | Open indicators demonstration | 1 | OID |
| 2 | Country | 8: Kenya, Nigeria, South Africa, Bangladesh, Philippines, Colombia, Jordan, United Kingdom | ISO 3166 alpha-3 (KEN, NGA, ZAF, BGD, PHL, COL, JOR, GBR) |

Country names and codes follow `countries.csv` in the CAMH tracker repository. No districts or facilities are created, because no open facility-level data exists and none will be invented.

In a real deployment the hierarchy would continue: National, District, Facility. The design records that extension but it is not built.

## Data elements and data set
- Three aggregate data elements, one per indicator, value types number or percentage, no disaggregation (the suicide series is the total across sexes).
- One data set, "Open indicators (annual)", period type Yearly, assigned to the eight country units.
- Values loaded by script from CSV through the Web API, not typed by hand, so the load can be repeated on any instance.

## Clinic reporting form (design only, no values)
A monthly facility form "Perinatal mental health screening at antenatal care" with example elements: first antenatal visits, women screened for depression, women screening positive, women referred or supported. It also records two validation rules (screened cannot exceed first visits; positive cannot exceed screened) and three user roles (clinic data entry, district reviewer, national viewer). It is documented here and in the admin notes only. No facility is created and no figures are entered.

## Dashboard (built 2026-11-05)
- Map of antenatal care coverage, latest survey year per country (not yet built: needs country boundaries).
- Line or point chart of suicide mortality by country.
- Table of population 0-14.
- A text box that states sources, licences and that values are survey-based and sparse.

## Where it is built
1. Learn the configuration steps in the public DHIS2 demo (version 2.43.2.1). The demo is reset periodically and its own data is generated training data, never presented as real.
2. Build the real configuration on a local DHIS2 instance (Docker 29.9 is installed on this Mac) so it persists, and export the metadata as JSON into `data/` so it can be rebuilt on any instance.

## Limits
Country-level survey and modelled estimates, not routine reporting. The clinic form is a design. There is no integration with any national system. The prototype does not demonstrate production readiness.
