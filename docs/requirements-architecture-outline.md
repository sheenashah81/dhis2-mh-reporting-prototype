# Requirements and architecture package: outline (draft 0.1, 2026-11-07)

Outline for the centrepiece document: requirements and architecture for adolescent mental health information exchange in Sri Lanka. Independent portfolio prototype; not affiliated with WHO, UNICEF, the DHIS2 team or any ministry of health. Nothing here describes an existing national system. Facts about Sri Lanka's systems are marked "to research" until a public source is found and cited.

| # | Section | What it says | Sources / inputs | Status |
|---|---|---|---|---|
| 1 | Purpose, scope and status | The use case, what the package covers, and what it does not claim (no deployment, no endorsement) | `CLAUDE.md` ground rules | Drafted in `docs/requirements-architecture-package.md` |
| 2 | Country context | Health system structure, current digital health systems, governance and foundational gaps, adolescent mental health service context | Public Sri Lanka sources, Global Digital Health Monitor (licence to check) | Drafted in the package; Annual Health Bulletin and Global Digital Health Monitor still to check |
| 3 | Use case and actors | Adolescent attends a facility, is screened, referred; data reported monthly; actors: clinic staff, district reviewer, national viewer | `docs/system-design.md` clinic form | Drafted in the package |
| 4 | Functional requirements | Numbered, prioritised, testable statements (record screening result, validate counts, route referral, report aggregates) | Section 3 | Drafted in the package (12 requirements) |
| 5 | Interoperability requirements | Identity of clients, facilities and health workers; shared terminology; exchange standards; consent and privacy for adolescents | OpenHIE and HIE reference architecture; national policy (to research) | Drafted in the package (21 requirements, 6 gaps) |
| 6 | Reference architecture | Components and flows: point-of-care application, interoperability layer, client, facility and health worker registries, terminology service, DHIS2 as aggregate reporting. One diagram, one table of component responsibilities | Section 5 | Drafted in the package (diagram, flows, responsibilities) |
| 7 | Standards and FHIR profiling | FHIR resources used (Patient, Organization/Location, Practitioner, QuestionnaireResponse, Observation, MeasureReport), what is profiled and why, terminology choices and their licence implications | HL7 FHIR specification; terminology licences (to check) | Drafted in the package |
| 8 | WHO SMART Guidelines alignment | Which WHO guidance applies to adolescent mental health screening, and whether a digital adaptation kit exists for it | WHO publications (existence to verify, not assumed) | Drafted in the package (no mental health kit found) |
| 9 | Demonstration | Synthetic-data exchange: clinic counts from DHIS2 expressed as a FHIR MeasureReport and exchanged with a public FHIR test server; what it proves and what it does not | `scripts/` (to build) | Drafted in the package; built as a local pipeline, not a MeasureReport exchange with a public server |
| 10 | Sequencing and costing approach | Foundations before applications; how costs would be estimated by component. Method only, no invented figures | Section 6 | Drafted in the package (method only, no figures) |
| 11 | Risks, assumptions, open questions | Including the gap: no open data on adolescent mental health service use | All sections | Drafted in the package |

## Order of work
Sections 1, 3 and 4 first (the content already exists in the design), then 2 and 8 (research), then 5 to 7 (architecture), then 9 (demonstration), then 10 and 11.

## Review step
Each section is checked for: claims traceable to a cited public source or labelled as design; no real personal or facility data; no implied endorsement.
