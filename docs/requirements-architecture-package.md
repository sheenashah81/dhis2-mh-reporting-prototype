# Requirements and architecture package: adolescent mental health information exchange, Sri Lanka

Draft 0.2, 2026-11-10. Independent portfolio prototype; not affiliated with WHO, UNICEF, the DHIS2 team or any ministry of health. Sections 1 to 11 follow the outline in `docs/requirements-architecture-outline.md`.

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

## 5. Interoperability requirements

Each requirement states its basis. "NDHGS" is the Ministry of Health's National Digital Health Guidelines and Standards, version 2 (2023), cited by clause. Status: **Specified** (the national standard states it), **Partly** (the standard covers part of it), **Gap** (the sources read are silent), **Design** (the author's proposal, not drawn from the standard). In the standard, "shall" is mandatory and "should" or "recommended" is not.

### Identity
| ID | Requirement | Basis | Status |
|---|---|---|---|
| IR-01 | An adolescent whose individual record is exchanged shall be identified by a Personal Health Number | NDHGS 7.1.1, 3.2.2 | Specified |
| IR-02 | The adolescent shall be positively identified through the national Master Patient Index before data is sent to the national electronic health record | NDHGS 7.2.3, 3.3.4 | Specified |
| IR-03 | The process for adolescents who do not hold a national identity document shall be defined, because the standard allows only people positively identified through the national identification system to be sent to the national record | NDHGS 3.3.4 | Gap |
| IR-04 | Every report and record shall carry the reporting facility's Health Institution Number, and the DHIS2 organisation unit for a facility shall carry that number as its code | NDHGS 3.2.3, 7.3.2 | Specified (HIN); Design (organisation unit mapping) |
| IR-05 | The clinician shall be identified by an individual provider identifier from the health worker registry | NDHGS 7.4, Table 5 | Specified |

### Exchange and terminology
| ID | Requirement | Basis | Status |
|---|---|---|---|
| IR-06 | Individual-level exchange shall use HL7 FHIR Release 4 and comply with the national FHIR profile | NDHGS 7.5.1, 3.3.2 | Partly: the standard says FHIR R4 "should" be used; the content of the national profile was not found |
| IR-07 | Aggregate exchange to the reporting system should use the IHE Aggregated Data Exchange standard | NDHGS 7.5.2 | Specified (recommended). Whether DHIS2 accepts it on the instance used here is to be tested |
| IR-08 | A screening result shall be sent to the national record as a health risk assessment with type, outcome and date | NDHGS 7.7.1, Table 6 | Specified for the data fields; the assessment types and outcome codes for adolescent mental health screening are a Gap |
| IR-09 | A referral shall be recorded as a follow-up care plan with identifier, category and description | NDHGS Table 6 | Specified for the data fields; referral categories are a Gap |
| IR-10 | Coded terms shall come from national standard vocabularies: ICD-10 for inpatient diagnoses (mandatory), ICPC-2 for outpatient reasons for encounter, SNOMED CT where used (recommended) | NDHGS 7.6 | Specified. Licence terms for each vocabulary must be checked before use; none is used in the demonstration |
| IR-11 | The screening instrument and its referral threshold shall be named and coded consistently across facilities | None found | Gap |
| IR-12 | A defined interoperability layer shall route exchanges, authenticate systems and log them | None found in the sources read | Gap |

### Consent, privacy and security
| ID | Requirement | Basis | Status |
|---|---|---|---|
| IR-13 | Personally identifiable data shall be used only for the purpose it was collected for, and disclosed otherwise only with written informed consent unless the law requires it | NDHGS 6.2.2, 6.2.3 | Specified |
| IR-14 | The rules for consent by or on behalf of adolescents (including the role of a parent or guardian) shall be defined | The standard defines a data subject to include a parent or guardian but gives no adolescent consent rule | Gap |
| IR-15 | Access shall be role-based, limited to need to know, with roles defined and documented | NDHGS 6.2.4, 6.2.5 | Specified |
| IR-16 | Every creation, reading, update and deletion of data shall be recorded in an event log | NDHGS 6.3.3 | Specified |
| IR-17 | Personal and health data shall be stored and backed up on servers within Sri Lanka's legal jurisdiction; central databases and middleware shall be hosted on government infrastructure unless the Ministry agrees otherwise | NDHGS 6.2.10, 2.1.9 | Specified |
| IR-18 | Individual adolescent mental health records shall not be sent to the aggregate reporting system; only counts shall | FR-12 | Design |

### Governance and assurance
| ID | Requirement | Basis | Status |
|---|---|---|---|
| IR-19 | A system that writes to the national record shall be approved by the Ministry of Health and listed in the Digital Health Software List | NDHGS 3.3.3, 3.1.1 | Specified |
| IR-20 | A security audit shall precede piloting, and a pilot shall be evaluated independently of any third party involved | NDHGS 3.1.10, 3.1.8 | Specified |
| IR-21 | Monthly counts derived from individual records shall equal the counts reported in the aggregate system for the same facility and month, and any difference shall be reported | None | Design |

### Gaps to carry forward
The sources read are silent on six points, listed here so the architecture and the M&E framework address them instead of assuming answers: identification of adolescents without an identity document (IR-03); the national FHIR profile content (IR-06); screening and referral codes (IR-08, IR-09, IR-11); the interoperability layer (IR-12); adolescent consent (IR-14); and whether aggregate systems such as DHIS2 are formally linked to the national record.

**Demonstration scope.** The demonstration on a laptop does not satisfy IR-17 or IR-19 and does not claim to; it uses synthetic data only, and it shows IR-01, IR-04, IR-06 to IR-09, IR-16, IR-18 and IR-21 working in a small form.

## 6. Reference architecture

A design for how adolescent mental health screening and reporting connects to the national components named in the standards. It is not a description of systems running in Sri Lanka. Component names follow the national standards (NDHGS v2); the OpenHIE role in brackets is the author's mapping.

### Diagram
![Reference architecture: point-of-care application, interoperability layer, national registries, national electronic health record and DHIS2, with individual flow A1-A3 and aggregate flows B0-B1](figures/architecture.svg)
Solid arrows are the main flows; dashed outlines mark components the sources do not describe (gaps); the dotted line is the alternative route for facilities without a point-of-care application. The editable source is `figures/architecture.mmd` (Mermaid).

### The two flows
| Step | Flow | What happens | Requirements |
|---|---|---|---|
| A1 | Individual | The application resolves the adolescent's PHN through the Master Patient Index | IR-01, IR-02, IR-03 |
| A2 | Individual | The facility's HIN and the clinician's identifier are checked against the registries | IR-04, IR-05 |
| A3 | Individual | The screening result and any referral are sent to the national record as FHIR resources, using the minimal dataset fields | IR-06, IR-08, IR-09, IR-16 |
| B1 | Aggregate | Monthly counts per facility are derived from the individual records and sent to DHIS2, as ADX if supported, otherwise through the DHIS2 web interface | IR-07, IR-18, IR-21 |
| B0 | Aggregate | Where a facility has no point-of-care application, staff enter the four counts directly in DHIS2 (the original reporting form) | FR-01 to FR-04 |

### Component responsibilities
| Component | Responsibility in this use case | Basis | In the demonstration |
|---|---|---|---|
| Point-of-care application | Captures screening and referral; sends individual records; for facilities without it, DHIS2 data entry (B0) is the route | NDHGS 3.2 | A script that generates synthetic records |
| Interoperability layer | Routes requests, authenticates systems, logs exchanges, applies consent rules | Gap | The pipeline script stands in; not a real layer |
| Master Patient Index | Resolves and confirms PHN | NDHGS 7.1, 7.2 | A simplified patient lookup on the FHIR server |
| Healthcare Facility Registry | Source of the HIN and facility attributes | NDHGS 7.3 | Synthetic facilities with illustrative HIN-style codes |
| Healthcare Provider Registry | Source of the provider identifier | NDHGS 7.4 | Synthetic providers |
| Terminology | Supplies codes for result and referral | NDHGS 7.6 (service itself a Gap) | A small local code list marked illustrative |
| National Electronic Health Record | Holds individual encounter data under the national FHIR profile | NDHGS 3.3 | A local FHIR server standing in |
| DHIS2 | Holds monthly counts, applies the three validation rules, serves dashboards and review | Project design | The local DHIS2 instance |

### Design choices
1. **Aggregate only to DHIS2.** Individual adolescent mental health records never reach the reporting system (IR-18). This limits exposure of sensitive data and keeps DHIS2 doing what it does best.
2. **The HIN is the shared key.** Using each facility's HIN as the DHIS2 organisation unit code lets counts from any source line up with the national facility registry (IR-04).
3. **Two routes into DHIS2, one set of checks.** Manual entry and derived counts both pass through the same three validation rules, and derived counts are reconciled against any manually entered ones (IR-21).
4. **Gaps are named as functions.** Because the sources do not describe an interoperability layer or terminology service, the package specifies what they must do (routing, authentication, logging, consent enforcement, code lookup) without prescribing a product.
5. **Foundations before applications.** The identity, registry and exchange components come first in any sequence; point-of-care applications connect to them afterwards. Section 10 develops the sequencing.

### Trust and hosting boundary
Everything inside "National services" is expected to run on government-controlled infrastructure within Sri Lanka (IR-17). The demonstration runs on a laptop and does not meet this; it shows interfaces and data shapes only.

## 7. FHIR approach

How the individual and aggregate flows would be expressed in HL7 FHIR Release 4, which the national standards name as the exchange format (IR-06). The content of Sri Lanka's national FHIR profile was not found in the sources read, so everything below is an illustrative profile for the demonstration. It makes no claim to conform to, or to stand in for, the national profile.

### Resources and what each carries
| Resource | Used for | Link to the national minimal dataset | Requirements |
|---|---|---|---|
| Patient | The adolescent: PHN identifier, birth date, gender | Healthcare recipient demographic data (Tables 3-4) | IR-01, IR-02 |
| Organization | The facility, with its HIN as identifier | Healthcare Institution Number, name | IR-04 |
| Practitioner | The clinician, with provider identifier | Provider identifier | IR-05 |
| Encounter | The visit: facility, clinician, date, type, reason | Healthcare encounter output (Table 5) | IR-06 |
| Observation | The screening outcome: instrument, score or result, date | Health risk assessment: type, outcome, date (Table 6) | IR-08 |
| ServiceRequest | The referral for an adolescent who screens positive | Referral as a recorded encounter output (7.7.1) | IR-09 |
| CarePlan | The follow-up care plan | Follow-up care plan (Table 6) | IR-09 |
| Consent | Consent to share the record; design only | None: a gap | IR-13, IR-14 |
| AuditEvent | The record of who created, read, changed or deleted data | Event log requirement (6.3.3) | IR-16 |
| Bundle | A submission of the above as one transaction | Minimal dataset submission (3.2.5) | IR-06 |
| Measure and MeasureReport | The definition of the four counts, and the monthly report of them | Aggregate exchange (7.5.2) | IR-07, IR-21 |

The mapping of screening to Observation, and of the follow-up plan to CarePlan, is the author's design choice; the national standard names the data fields, not the FHIR resources.

### What the illustrative profile constrains
- **Patient:** a PHN identifier is required; birth date is required; the person is aged 10 to 19 at the encounter.
- **Observation (screening):** a code from the illustrative screening code list; a result; a link to the patient, the encounter and the performer; a date.
- **ServiceRequest:** may exist only where a linked screening Observation is positive.
- **MeasureReport:** period is one calendar month; reporter is a facility identified by HIN; four groups, one for each count (`AMH_VISITS`, `AMH_SCREENED`, `AMH_POSITIVE`, `AMH_REFERRED`).
- **Every resource** carries a tag marking it synthetic.

**Status: design.** The profile is not yet written as FHIR StructureDefinition files and the official HL7 FHIR validator is not run. Today the constraints above are enforced by the offline tests on the generated data (section 9); a formal profile and validator run are the next step for a fuller build.

### Identifiers and codes
- **Identifiers.** The demonstration uses synthetic PHN-style and HIN-style values that deliberately do not follow the real formats, so they cannot be mistaken for real people or facilities, under namespace URIs that are labelled illustrative.
- **Screening instrument.** No national instrument or code list was found (IR-11). The demonstration uses a small illustrative code list and does not name a real instrument as the national choice.
- **Clinical vocabularies.** ICD-10, ICPC-2 and SNOMED CT are named in the national standard (IR-10). Their licence terms have not been checked, so none is used in the demonstration. A real design would check each before use, in particular SNOMED CT, which has its own licensing arrangements.

### From the MeasureReport to DHIS2
**Status: design.** The demonstration does not create a MeasureReport. It derives the four counts directly from the stored resources and imports them into DHIS2 as data values; the table shows how a MeasureReport would map to the same import.

| FHIR element | DHIS2 element |
|---|---|
| MeasureReport.reporter (facility, HIN) | Organisation unit, matched by code |
| MeasureReport.period (one month) | Period, monthly |
| MeasureReport.group code (`AMH_VISITS` and so on) | Data element, matched by code |
| MeasureReport.group.measureScore or count | Data value |

The counts are sent through the DHIS2 web interface for data values, matching organisation units and data elements by code. ADX is the standard the national document recommends for aggregate exchange (IR-07); whether the local DHIS2 instance accepts it is to be tested, and if it does not, the package will say so and use the data values route.

### What the demonstration proves, and what it does not
**Checks the automated tests make, using synthetic data only** (16 tests; detail in section 9):
1. The generator gives identical output on every run, and every resource is tagged synthetic.
2. Identifiers cannot be mistaken for real ones, and every adolescent is aged 10 to 19 at the visit.
3. All references between resources resolve, and a referral exists only after a positive screening.
4. The counts the data was built to give equal an independent count of the records, and the three validation rules hold (FR-03).
5. After loading into the FHIR server, the counts derived from the stored records equal the expected counts (IR-21), and the loader refuses any server other than the local one.
6. The counts imported into DHIS2 equal the derived counts, the rules show no violations on clean data, and two planted errors are caught.

Only aggregate counts are sent to DHIS2 by construction (the import script reads only the derived counts file; IR-18). That is a design property of the script, not a separate test.

**What it does not prove.** Conformance to the national FHIR profile; a working interoperability layer, registry or national record (stand-ins only); consent handling for adolescents (IR-14); hosting or approval requirements (IR-17, IR-19); behaviour at national scale; or the performance of DHIS2 as a receiver of ADX. Any public FHIR test server shows data to everyone and may be reset, so only synthetic records are ever sent to it.

## 8. Alignment with WHO guidance

This section records what WHO guidance exists that a Sri Lankan adolescent mental health reporting design could build on, what was checked, and what follows for this package. Sources are in `docs/research-sri-lanka.md` (sources 12 to 15), read on 2026-11-10.

### What SMART Guidelines are, in one paragraph
WHO's SMART Guidelines turn a clinical guideline into material a digital system can use, in layers. WHO's published list labels its **digital adaptation kits** (DAKs) as the operational layer (L2) and its HL7 FHIR implementation guides as the machine-readable layer (L3). Each kit links a data dictionary, decision-support logic, an indicator table and functional and non-functional requirements. The narrative guideline (L1) and executable software (L4) layers are described in secondary sources found by search, not in the WHO pages read, so they are not relied on here.

### What exists for mental health
| Question | Finding | Source |
|---|---|---|
| Is there a published DAK or SMART Guideline for mental health, depression or adolescent mental health? | **No.** WHO's SMART Guidelines page (marked last updated November 2025) lists published kits for antenatal care, family planning, postnatal care, HIV, tuberculosis, child health in humanitarian emergencies, immunizations, birth defects surveillance, infectious disease surveillance and others. None is on mental health. | Source 12 |
| Is one announced? | The only item listed as upcoming is community health. A 2025 conference abstract mentions a framework for a kit on depressive and psychotic disorders; it was seen only as a search result, so it is an unverified lead, not evidence that one is under way. | Sources 12, 13 |
| What clinical guidance does WHO provide for mental health in general health care? | The mhGAP programme: the mhGAP guideline (third edition, 20 November 2023) and the mhGAP Intervention Guide, for non-specialist health workers. The 2010 version of the Intervention Guide names developmental and behavioural disorders in children and adolescents, depression and self-harm/suicide among its priority conditions. These are clinical, not data-exchange, products. | Sources 14, 15 |
| Is there a digital adaptation of the adolescent content? | None was found. | Sources 12, 14 |

One inconsistency is recorded rather than resolved: an earlier WHO brief (February 2022) lists a kit on adolescent sexual and reproductive health, which does not appear in the current SMART Guidelines list. It does not concern mental health either way.

### What follows for this package
1. **There is no WHO L2 or L3 content to inherit for this use case.** The data elements, validation rules and the illustrative FHIR profile in sections 4 and 7 are therefore the package's own design, labelled illustrative. They are not a DAK and are not presented as WHO-aligned.
2. **The DAK structure is still a sound template for the gap.** Personas, a workflow, a data dictionary, decision rules and aggregate indicators are what sections 3, 4 and 7 already contain. If WHO publishes a kit, the work is to map the package's data dictionary to the kit's, not to rebuild it. This is design intent, not something demonstrated.
3. **The screening instrument and referral threshold are not defined here.** Both are clinical choices for the Ministry and its specialists, informed by mhGAP and national guidance. The demonstration uses a labelled illustrative result code and no real instrument.
4. **Licence limits reuse.** The mhGAP guideline is published under CC BY-NC-SA 3.0 IGO. The package cites it and does not copy its text. This prototype claims no conformance to any WHO SMART Guideline, kit or implementation guide.
5. **The design stays open to WHO content.** Terminology and resource choices in section 7 use standard FHIR R4 and national code systems, so a later FHIR implementation guide for mental health could be adopted without rebuilding the exchange layer.

### Not checked
Whether WHO or the Ministry has indicator guidance specific to adolescent mental health service reporting; the content of the current mhGAP Intervention Guide edition beyond the listings above; and whether Sri Lanka's Ministry has adapted mhGAP nationally. These are added to the open questions.

## 9. Demonstration

A working demonstration of the aggregate flow (B1 in section 6) on synthetic data. It is a small, reproducible pipeline that anyone with Docker and Python 3.9 or later can run; the repository's README gives the commands.

### What runs
```
generate synthetic records -> load into a local FHIR R4 server -> derive monthly counts per clinic
   -> compare with the expected counts -> import into DHIS2 by code -> run validation rules
```
| Step | Script | What it does |
|---|---|---|
| 1 | `scripts/generate_synthetic_fhir.py` | Builds 90 synthetic adolescents and 271 FHIR resources for three synthetic clinics over three months (Oct to Dec 2025), from a fixed seed, so the output is identical every run. Each resource is tagged synthetic; identifiers do not follow the real national formats. |
| 2 | `scripts/load_fhir.py` | Loads the bundle into a local HAPI FHIR server (version 7.4.0, FHIR R4) and verifies it. Refuses any server other than the local computer. |
| 3 | `scripts/derive_counts.py` | Counts first visits, screenings, positive results and referrals per clinic and month from the stored resources, and compares them with the counts the data was built to give. |
| 4 | `scripts/import_counts_dhis2.py` | Sends the 36 counts (3 clinics, 3 months, 4 data elements) to a local DHIS2 2.43.2.1, matching clinics and data elements by code, and reads them back. |
| 5 | `scripts/run_dhis2_validation.py` | Runs the three validation rules: screened <= visits, positive <= screened, referred <= positive. |

The DHIS2 side holds a monthly data set, three validation rules, two charts, a table and a dashboard of the synthetic counts, each labelled synthetic. The metadata is exported to `data/dhis2-metadata.json`, and `scripts/rebuild_dhis2_from_export.py` rebuilds it on an empty DHIS2. That rebuild was run on a throwaway instance on 2026-11-10: 34 objects imported with none rejected, and all 16 tests passed.

### How it is checked
- **16 automated tests:** 9 offline (the generated data), 3 on the FHIR side, 4 across FHIR and DHIS2. A planted-error test sets two deliberately wrong values in DHIS2, checks that exactly the two matching rules fire, then restores the correct values.
- **On every push to GitHub:** the offline tests run on Python 3.9 and 3.12, and a job starts a FHIR server in a container and runs the FHIR-side tests. The tests that need DHIS2 are skipped there, with the reason shown, and are run locally.

### What it shows
That individual-level records in a standard format can be turned into the same aggregate figures a district reviewer sees in DHIS2, with the count logic written down and tested, and with errors caught by rules.

### What it does not show
- Conformance to the national FHIR profile (its content was not found), or to any WHO SMART Guideline or implementation guide (section 8).
- A formal FHIR profile checked by the HL7 validator, or a MeasureReport exchange (section 7: design).
- ADX exchange. Counts go in through the DHIS2 data value interface; whether ADX is accepted was not tested.
- An interoperability layer, registries, a national health record or a point-of-care application. The FHIR server stands in for all of them.
- Consent handling for adolescents, in-country hosting or Ministry approval, or behaviour at national scale.
- Anything about real clinics, adolescents or services. All records are synthetic; the only real data in the repository is three World Bank country indicators (prenatal care, suicide mortality and population aged 0 to 14; 449 values for eight countries, CC BY 4.0) held by the earlier build. Licences for four Sri Lanka indicators are recorded in `data/licence-check.md`, but their values are not yet loaded.

## 10. Sequencing and costing approach

A method, not a plan and not an estimate. It states the order in which the components in section 6 would be put in place and how their costs would be worked out once a country team supplies the inputs. It contains no cost figures, because none can be derived from the sources read, and it is not a proposal for any ministry.

### Sequencing principle
Foundations first, applications second: a point-of-care application is only worth connecting once identity, facility and provider checks and shared codes exist for it to use (design choice 5, section 6). The one exception is the manual route (B0), which needs only DHIS2 and a form, so it can start earliest and gives a baseline to reconcile later derived counts against (IR-21).

| Phase | Purpose | What is done | Depends on | Decision before moving on |
|---|---|---|---|---|
| 0. Confirm what exists | Avoid rebuilding national components | Establish, from the Ministry, which registries, record services and DHIS2 instances are live and who runs them; close the six gaps in section 5 as far as documents allow | Ministry access | Which components are reused, which are missing |
| 1. Governance and content | Settle the rules the systems enforce | Adolescent consent and access rules (IR-14); screening instrument and referral pathway agreed by clinical leads (IR-11); code lists chosen after licence checks (IR-10); hosting rules confirmed (IR-17, IR-19) | Phase 0 | Approved rules and code lists |
| 2. Manual reporting | Get a trustworthy baseline | Route B0: the monthly form and three validation rules in the national DHIS2, for a small set of facilities; training and supervision; reporting-rate and data-quality review | Phase 1 (form content) | Reporting is regular and passes the rules |
| 3. Identity and exchange | Let records and counts flow automatically | Connect to the identity, facility and provider registries (A1, A2); implement the national FHIR profile and the exchange route; send individual records to the national record (A3); derive counts and import them (B1) | Phases 0 and 1; registries live | Derived counts reconcile with manual ones |
| 4. Applications and scale | Reduce double entry | Connect point-of-care applications to the exchange; extend to more facilities in stages; retire manual entry only where derived counts have been reconciled | Phase 3 | Adoption and data-quality indicators (M&E framework) |

Phases 1 and 2 can overlap; phase 3 cannot start before the registries it needs are confirmed live. Each phase ends with a decision, so a stop or a change of course is possible at any gate.

### Costing method
1. **List the components actually needed**, from the phase 0 result, using section 6. A component that already exists nationally costs only its connection, not its construction.
2. **For each component, list cost lines by category:** hosting and infrastructure; software (licences, or development and customisation effort); integration and testing; content (code lists, form design, profile work); training; supervision and support; governance and security review.
3. **Separate one-time from recurring cost.** Hosting, support, licence renewals and refresher training recur every year and are the usual cause of an under-estimate; they are shown as annual lines.
4. **Tie each line to a unit that drives it:** number of facilities, users, trainees, supported systems or months of effort. A line without a driver is a placeholder and is marked as one.
5. **Take prices from the country's own sources** (existing contracts, government rates, procurement records), not from other countries, and record each source and date. Where none exists, the line stays blank rather than filled with an assumption.
6. **Show ranges and the assumptions behind them,** and re-run the totals when phase 0 or a pilot changes a driver.
7. **Report cost per component and per phase,** so a funder can see what each gate buys.

A costing template in a spreadsheet would follow this structure. Whether a published digital health costing tool exists and fits was not checked and is an open question.

### What this does not do
It does not estimate effort or cost, does not assume any component exists, and does not replace national planning. The sequence is a design argument from the dependencies in section 6; the demonstration does not test it.

## 11. Risks, assumptions and open questions

### Assumptions
Each assumption is a statement the design relies on and that has not been confirmed.
| # | Assumption | Where it matters | How it would be checked |
|---|---|---|---|
| A1 | The national identity, registry and record components described in the standards (NDHGS v2) are, or will be, in service | Sections 5, 6, phase 3 of section 10 | Phase 0: ask the Ministry; the sources read describe specifications, not deployment status |
| A2 | A routine reporting system based on DHIS2 exists or can be used for national aggregate reporting | Sections 6, 9 | Phase 0; the sources read do not confirm DHIS2's role |
| A3 | Adolescents attending a facility can be identified well enough to link records, or counts can be derived without linking | IR-03 | Open: the sources are silent on adolescents without identity documents |
| A4 | A national screening instrument and referral pathway exist or will be agreed | IR-08, IR-09, IR-11 | Clinical leads; none is assumed in the demonstration |
| A5 | Four counts (visits, screened, positive, referred) are the right monthly minimum | Section 4; the DHIS2 form | Review with service managers; the form is illustrative |

### Risks
| # | Risk | Effect | Response in the design | Status |
|---|---|---|---|---|
| R1 | Building what already exists nationally | Duplicated effort, a parallel system | Phase 0 confirms existing components before anything is built; the package connects to national components | Open until A1 and A2 are confirmed |
| R2 | Sensitive data on adolescents is exposed | Harm to adolescents; loss of trust | Aggregate only to DHIS2 (IR-18); consent and access rules before individual exchange (IR-14); in-country hosting (IR-17) | Design only; consent rules are a gap |
| R3 | Counts from individual records and from manual entry disagree | Distrust of the figures | Same three validation rules on both routes; reconciliation (IR-21) | Shown on synthetic data only |
| R4 | Small numbers identify individuals | Privacy breach in small facilities or districts | Not yet addressed: needs a suppression or aggregation rule agreed with the Ministry | Open |
| R5 | A screening result is miscounted because the instrument or code list differs from the national one | Wrong figures | Codes and thresholds are taken from national clinical guidance, not set by the design | Open (A4) |
| R6 | Clinic staff do not enter or send data reliably | Incomplete reporting | Adoption and data-quality indicators in the M&E framework; manual route first as a baseline | Framework still to write |
| R7 | The demonstration is read as evidence of a working national system | Overstated claims | Every section states what is design, synthetic or simulated; section 9 lists what the demonstration does not show | Controlled by wording; reviewed each section |
| R8 | Licence terms restrict reuse of standards, terminologies or WHO content | Unlawful copying; blocked adoption | Licences checked before use; WHO text cited, not copied; clinical vocabularies not used until checked | Ongoing |
| R9 | Dependence on one software product | Lock-in | Standards (FHIR, ADX) at the boundaries; component responsibilities written as functions, not products | Design only |

### What the evidence cannot support
- **Service use.** No open, machine-readable routine series on adolescent mental health service use in Sri Lanka was found in the sources searched (listed with dates in the research register). Survey prevalence estimates exist, and some service statistics appear in published institutional reports that could not be opened. The package therefore sets no baseline or target for service use.
- **System status.** Statements about Sri Lanka's digital systems rest on specifications and a case study, not on confirmation that they run.
- **Effect.** Nothing here shows that the design improves reporting or care; that is what the M&E framework is meant to measure in a real pilot.

## Open questions
- Which screening questionnaire and referral threshold are used nationally (to research; none is assumed here).
- The age bands and sex disaggregation required for equity analysis.
- Consent and privacy rules for adolescents, and who may see which data.
- Whether WHO or the Ministry of Health has indicator guidance for adolescent mental health service reporting, and whether mhGAP has been adapted nationally in Sri Lanka (section 8).
- Whether a published digital health costing tool exists and suits this scope (section 10).
