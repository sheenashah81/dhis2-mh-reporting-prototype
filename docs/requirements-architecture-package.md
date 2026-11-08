# Requirements and architecture package: adolescent mental health information exchange, Sri Lanka

Draft 0.1, 2026-11-07. Independent portfolio prototype; not affiliated with WHO, UNICEF, the DHIS2 team or any ministry of health. Sections 2 and 5 to 11 follow the outline in `docs/requirements-architecture-outline.md` and are not yet written.

## 1. Purpose, scope and status

**Purpose.** Set out what routine adolescent mental health reporting needs from a national digital health environment, so that the reporting tool connects to shared foundations instead of becoming another isolated application.

**Scope.** One use case: monthly facility reporting of adolescent (aged 10-19) mental health screening, with referral of adolescents who screen positive. Sri Lanka is the primary case. The package covers requirements, architecture and a small demonstration of data exchange.

**Status and limits.**
- This is a design. No system described here is deployed, and no national rollout or real health information exchange is claimed.
- Country-level indicators in the DHIS2 build are real, open and licence-checked (`data/licence-check.md`). The clinic form, its values and any exchange demonstration are illustrative or synthetic. No real patient, personal or facility data is used.
- Whether open data exists on adolescent mental health service use in Sri Lanka is being verified (`docs/research-sri-lanka.md`). Early search found survey prevalence estimates and institutional report statistics, but no open machine-readable routine series. The package will state the finding with its sources and search dates, and will not fill any gap with invented figures.
- Statements about Sri Lanka's current systems are made only where a public source is cited (section 2, not yet written).

## 3. Use case and actors

**Use case: screen, refer and report.**
1. An adolescent attends a facility and is registered or identified.
2. Clinic staff complete a standard mental health screening questionnaire.
3. If the result is at or above the referral threshold, the adolescent is referred or supported.
4. At month end, the facility reports counts of visits, screenings, positive results and referrals.
5. A district reviewer checks the report and approves it or returns it for correction.
6. A national viewer reads aggregated results on a dashboard.

**Actors.**
| Actor | Role in the use case |
|---|---|
| Clinic staff (data entry) | Screen adolescents, record outcomes, enter and complete the monthly report for their facility |
| District reviewer | Review validation results, approve or return reports for facilities in their district |
| National viewer | Read aggregated data; no access to individual facility reports |
| Aggregate reporting system (DHIS2 in this design) | Hold monthly counts, apply validation rules, serve dashboards |
| Shared services (registries, terminology service, interoperability layer) | Provide identity, codes and exchange; detailed in sections 5 and 6 |

**Data reported (illustrative).** Four monthly counts per facility: adolescent first visits (`AMH_VISITS`), adolescents screened (`AMH_SCREENED`), screening positive (`AMH_POSITIVE`), referred or supported (`AMH_REFERRED`). Definitions and the three validation rules are in `docs/system-design.md`.

## 4. Functional requirements

Priority: M = must, S = should. Each requirement traces to a use case step.

| ID | Requirement | Step | Priority |
|---|---|---|---|
| FR-01 | The system shall let authorised clinic staff record a monthly report for their own facility only | 4 | M |
| FR-02 | The report shall contain the four counts defined in section 3 for the facility and month | 4 | M |
| FR-03 | The system shall reject or flag a report where screened exceeds first visits, positive exceeds screened, or referred exceeds positive, and show a message naming the rule | 4 | M |
| FR-04 | The system shall let a user correct a flagged value or confirm it before completing the report | 4 | M |
| FR-05 | The system shall let a district reviewer view all completed reports for facilities in their district and approve or return each one | 5 | M |
| FR-06 | The person who enters a report shall not be the person who approves it | 5 | M |
| FR-07 | The system shall let a national viewer see aggregated data by district and country without access to individual facility entries | 6 | M |
| FR-08 | Each user shall see only the organisation units assigned to them and those below them | 1-6 | M |
| FR-09 | The system shall record who entered, changed and approved each report, and when | 4-5 | M |
| FR-10 | The system shall show reporting completeness and timeliness by facility and district | 5-6 | S |
| FR-11 | The system shall show rates derived from the counts (for example share screened and share screening positive) with the definitions visible | 6 | S |
| FR-12 | Data entered for an adolescent shall not leave the facility as an individual record in this use case; only aggregate counts are reported | 4 | M |

FR-12 keeps the reporting use case free of individual-level data. Individual-level exchange (referral between services) is a separate use case, addressed in the interoperability requirements in section 5.

## Open questions for later sections
- Which screening questionnaire and referral threshold are used nationally (to research; none is assumed here).
- The age bands and sex disaggregation required for equity analysis.
- Consent and privacy rules for adolescents, and who may see which data.
