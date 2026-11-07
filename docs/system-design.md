# System design (v0.2, 2026-11-07)

Design for an adolescent mental health routine reporting form in Sri Lanka, how it attaches to a DHIS2 configuration holding real open indicators, and how it would exchange data with other systems through FHIR. Independent portfolio prototype; not affiliated with WHO, UNICEF, the DHIS2 team or any ministry of health.

## Purpose
Show, for one country, how adolescent mental health reporting can be designed so it connects to national systems instead of becoming another isolated application. The design covers platform configuration (organisation units, data elements, data sets, roles, validation, dashboard), requirements and architecture for information exchange (registries, terminology, FHIR), and monitoring and evaluation of the tool. Sri Lanka is the primary case. Companion documents (to be written): requirements and architecture package, situation analysis, M&E framework.

## Data position
- Real: country-level open indicators below, each with a recorded licence (`data/licence-check.md`).
- Illustrative or synthetic: the clinic form, its values, and any FHIR exchange. No real patient, facility or personal data is used.
- Gap: no open country series measures adolescent mental health service use or outcomes. The system states this and the clinic form shows how routine reporting would close it.

## Indicator list (Sri Lanka)
| # | Indicator | Code | Years in Sri Lanka | Licence | Role in the system |
|---|---|---|---|---|---|
| 1 | Adolescent fertility rate (births per 1,000 women ages 15-19) | SP.ADO.TFRT | 1960-2024 | CC BY-4.0 | Adolescent health context; long, recent series |
| 2 | Secondary school enrolment (% gross) | SE.SEC.ENRR | 1970-2023 | CC BY-4.0 | Adolescent access and equity context |
| 3 | Births attended by skilled health staff (%) | SH.STA.BRTC.ZS | 1987-2016 | CC BY-4.0 | Health service reach |
| 4 | Pregnant women receiving prenatal care (%) | SH.STA.ANVC.ZS | 1993-2016 | CC BY 4.0 | Health service reach |

Coverage was checked against the World Bank API on 2026-11-07. Survey-based series (3 and 4) are sparse and end in 2016, so charts show points, not continuous lines. Suicide mortality and population 0-14 were considered and dropped: they do not connect closely enough to the adolescent mental health use case.

## Organisation unit hierarchy
Planned: Sri Lanka at country level, with the extension National, Province, District, Facility recorded as design only. No open facility-level data exists and none will be invented.

The DHIS2 instance currently holds the earlier build (1 root, 8 countries, earlier indicators). It will be rebuilt for the Sri Lanka scope from the scripts in `scripts/`; until then the earlier build is not part of the case.

## Clinic reporting form (design only, no values)
A monthly facility form, "Adolescent mental health screening". It is a labelled design: no facility is created and no figures are entered. All names below are illustrative.

### Data elements (illustrative)
| Code | Data element | Meaning |
|---|---|---|
| AMH_VISITS | Adolescent first visits | Adolescents aged 10-19 attending a first visit to the service in the month |
| AMH_SCREENED | Adolescents screened | Adolescents among those visiting who completed a standard mental health screening questionnaire |
| AMH_POSITIVE | Adolescents screening positive | Adolescents screened whose result was at or above the questionnaire's referral threshold |
| AMH_REFERRED | Adolescents referred or supported | Adolescents screening positive who were referred or received support |

The form is aggregate (counts only, no individual records), period type Monthly, reported at facility level.

### Validation rules (illustrative)
Each rule compares two values for the same facility and month. A rule fails when the left side is greater than the right side; the person entering data sees the message and corrects the entry or confirms it before completing the form.

| # | Rule | Left side | Operator | Right side | Message shown |
|---|---|---|---|---|---|
| 1 | Screened does not exceed first visits | AMH_SCREENED | <= | AMH_VISITS | "Adolescents screened cannot exceed adolescent first visits." |
| 2 | Positive does not exceed screened | AMH_POSITIVE | <= | AMH_SCREENED | "Adolescents screening positive cannot exceed adolescents screened." |
| 3 | Referred does not exceed positive | AMH_REFERRED | <= | AMH_POSITIVE | "Adolescents referred or supported cannot exceed adolescents screening positive." |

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

## Dashboard (earlier build 2026-11-05; to be rebuilt for Sri Lanka)
Planned content: point or line charts of the four indicators for Sri Lanka, a text box stating sources, licences and that survey values are sparse, and a map of Sri Lanka by district once boundaries are licence-checked. The earlier dashboard (prenatal care, suicide mortality, population 0-14 across eight countries) exists in the local instance and is superseded.

## Where it is built
1. Learn the configuration steps in the public DHIS2 demo (version 2.43.2.1). The demo is reset periodically and its own data is generated training data, never presented as real.
2. Build the real configuration on a local DHIS2 instance (Docker 29.9 is installed on this Mac) so it persists, and export the metadata as JSON into `data/` so it can be rebuilt on any instance.

## Limits
Country-level survey and modelled estimates, not routine reporting. The clinic form is a design. There is no integration with any national system. The prototype does not demonstrate production readiness.
