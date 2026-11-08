# Requirements and architecture package: adolescent mental health information exchange, Sri Lanka

Draft 0.1, 2026-11-07. Independent portfolio prototype; not affiliated with WHO, UNICEF, the DHIS2 team or any ministry of health. Sections 5 to 11 follow the outline in `docs/requirements-architecture-outline.md` and are not yet written.

## 1. Purpose, scope and status

**Purpose.** Set out what routine adolescent mental health reporting needs from a national digital health environment, so that the reporting tool connects to shared foundations instead of becoming another isolated application.

**Scope.** One use case: monthly facility reporting of adolescent (aged 10-19) mental health screening, with referral of adolescents who screen positive. Sri Lanka is the primary case. The package covers requirements, architecture and a small demonstration of data exchange.

**Status and limits.**
- This is a design. No system described here is deployed, and no national rollout or real health information exchange is claimed.
- Country-level indicators in the DHIS2 build are real, open and licence-checked (`data/licence-check.md`). The clinic form, its values and any exchange demonstration are illustrative or synthetic. No real patient, personal or facility data is used.
- Whether open data exists on adolescent mental health service use in Sri Lanka is being verified (`docs/research-sri-lanka.md`). Early search found survey prevalence estimates and institutional report statistics, but no open machine-readable routine series. The package will state the finding with its sources and search dates, and will not fill any gap with invented figures.
- Statements about Sri Lanka's current systems are made only where a public source is cited (section 2).

## 2. Country context: Sri Lanka

Evidence base: `docs/research-sri-lanka.md` (source numbers in brackets). Statements here come only from sources read in full. Anything not found is said so.

**Health system.** The national standards document states that the state sector provides about half of outpatient treatment, 95% of hospitalisations and 99% of preventive care, so improvements in state systems reach most of the population [2b].

**Digital health governance.** A National eHealth Steering Committee oversees digital health, with a Technical Working Group on Digital Health Standards and Interoperability that reviewed the national standards; the Ministry of Health's Health Information Unit issues identifiers and registries [2b]. A case study of the national Digital Health Blueprint reports that it was built with an enterprise architecture method (TOGAF), aimed to align with OpenHIE and FHIR, and produced an interoperability plan, a procurement plan, and advocacy and training plans. It also reports plans to assess digital maturity across facility tiers and a next step of detailed FHIR profiles [2]. The Health Information Unit was revising the national digital health architecture when the standards were issued [2b].

**Foundations specified in the national standards (version 2, 2023)** [2b]:
| Component | What the standard says |
|---|---|
| Client identity | Personal Health Number (PHN) required to link people to records; national Master Patient Index maintained by the Ministry |
| Facility registry | Health Institution Number (HIN), 10 characters, with district, province, category and ownership |
| Health worker registry | Maintained by the Ministry for state sector systems |
| National Electronic Health Record | Ministry-owned, FHIR-profiled, approved record systems submit a minimal dataset that includes risk assessments |
| Exchange standards | FHIR R4 recommended; IHE Aggregated Data Exchange (ADX) recommended for aggregate data |
| Terminology | ICD-10 mandatory for inpatient diagnoses; SNOMED CT and ICPC-2 recommended elsewhere |
| Privacy and hosting | Consent, role-based access, full audit log, data stored within Sri Lanka, government hosting by default |

These are requirements on systems ("shall" and "should"). Which components are live, and at what scale, has not been confirmed from a primary source. The standards do not mention mental health, adolescents or DHIS2, and do not describe how aggregate reporting relates to the national record.

**Adolescent mental health: need.** In the 2016 school-based health survey, analysed in a peer-reviewed paper (CC BY 4.0), 3.7% of 3,262 adolescents reported suicidal ideation, 20.2% anxiety and 30.8% loneliness [1]. The survey microdata is not used here because its access conditions do not fit an open repository (`data/licence-check.md`). The paper itself notes that its background rests on limited data from outpatient child and adolescent mental health services [1].

**Adolescent mental health: policy and services.** In its 2020 report to WHO, Sri Lanka answered that it has a stand-alone mental health policy or plan, a mental health law, and child and adolescent mental health policies or plans; it lists school-based and maternal mental health programmes as functioning; and it reports that mental health specific data were compiled for the public sector in the last two years. Outpatient facilities and visits specifically for children and adolescents are shown as not reported [8]. This is a self-report to WHO and the values are cited, not reused.

**What was not found.** Searches on 2026-11-08 found no open, machine-readable routine series on adolescent mental health service use (sources searched are listed in the research register). Reports from the National Institute of Mental Health could not be opened, and the Ministry of Health's Annual Health Bulletin has not yet been checked for mental health clinic data. The gap is therefore stated narrowly: not found in the sources searched, not shown not to exist.

**Implication for the design.** The foundations a reporting tool needs (identity, facility and worker registries, FHIR, ADX) are specified nationally. The design question is how adolescent mental health screening and referral connect to them, not how to build them. Sections 5 to 7 address this.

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
