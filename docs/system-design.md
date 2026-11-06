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
A monthly facility form, "Perinatal mental health screening at antenatal care". It is a labelled design: no facility is created and no figures are entered. All names below are illustrative.

### Data elements (illustrative)
| Code | Data element | Meaning |
|---|---|---|
| PMH_VISITS | First antenatal visits | Women attending a first antenatal visit in the month |
| PMH_SCREENED | Women screened for depression | Women of those visiting who completed a standard screening questionnaire |
| PMH_POSITIVE | Women screening positive | Women screened whose result was at or above the questionnaire's referral threshold |
| PMH_REFERRED | Women referred or supported | Women screening positive who were referred or received support |

The form is aggregate (counts only, no individual records), period type Monthly, reported at facility level.

### Validation rules (illustrative)
Each rule compares two values for the same facility and month. A rule fails when the left side is greater than the right side; the person entering data sees the message and corrects the entry or confirms it before completing the form.

| # | Rule | Left side | Operator | Right side | Message shown |
|---|---|---|---|---|---|
| 1 | Screened does not exceed first visits | PMH_SCREENED | <= | PMH_VISITS | "Women screened cannot exceed first antenatal visits." |
| 2 | Positive does not exceed screened | PMH_POSITIVE | <= | PMH_SCREENED | "Women screening positive cannot exceed women screened." |
| 3 | Referred does not exceed positive | PMH_REFERRED | <= | PMH_POSITIVE | "Women referred or supported cannot exceed women screening positive." |

Rule 1 assumes screening takes place at the first visit. If a programme screened at later visits, rule 1 would be redefined; the assumption is recorded here so it is a deliberate choice.

### User roles (illustrative)
| Role | Works at | Can do | Cannot do |
|---|---|---|---|
| Clinic data entry | Facility | Enter and edit monthly values for their own facility; run validation; complete the form | See other facilities; change metadata |
| District reviewer | District | View all facilities in their district; review validation results; approve or return forms | Enter values; change metadata |
| National viewer | National | View dashboards and aggregated data for the whole country | Enter or edit values; see individual facility forms |

Access follows the hierarchy: each user is assigned organisation units, and sees those and the units below them. Data entry and review are kept separate, so the person who enters a value is not the person who approves it.

### What is built
Nothing in this section is a reporting system in use. A later step may configure the three roles and three rules in the local DHIS2 instance on a placeholder test unit, to show the configuration works, with the unit and any test entries labelled as illustrative.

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
