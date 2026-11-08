# Architecture outline for sections 5 to 7 (draft for approval, 2026-11-08)

Design proposal, not a description of Sri Lanka's deployed systems. Component names follow the national standards (NDHGS v2) with the matching OpenHIE role in brackets; the mapping is the author's design analysis.

## Components
| Component | Role in this use case | Source for its existence |
|---|---|---|
| Point-of-care application (EMR or mental health tool) | Records screening and referral for an adolescent | NDHGS v2, 3.2 |
| Master Patient Index (client registry) | Resolves the adolescent's PHN | NDHGS v2, 7.1-7.2 |
| Healthcare Facility Registry (facility registry) | Supplies the HIN used to identify the reporting facility | NDHGS v2, 7.3 |
| Healthcare Provider Registry (health worker registry) | Identifies the clinician | NDHGS v2, 7.4 |
| Terminology (terminology service) | Codes for screening result and referral | NDHGS v2, 7.6; service not described in the sources read |
| National Electronic Health Record (shared health record) | Holds individual encounter data | NDHGS v2, 3.3 |
| DHIS2 (aggregate reporting / HMIS) | Monthly counts, validation, dashboards | Project design; DHIS2 use in Sri Lanka not confirmed from a primary source |
| Interoperability layer | Routes and secures exchange between the above | Not described in the sources read: a gap to specify |

## Two flows
1. **Aggregate flow (built in the demonstration).** The facility's four monthly counts are entered in DHIS2 against an organisation unit coded with the facility's HIN. The counts are expressed as a FHIR MeasureReport, and exchanged with a FHIR server. ADX is the recommended aggregate standard; whether DHIS2 export in ADX format works on the local instance is to be tested.
2. **Individual flow (designed, not built).** Screening and referral recorded for a person identified by PHN, sent to the NEHR as FHIR resources (Patient, Encounter, QuestionnaireResponse or Observation, ServiceRequest), and the monthly counts derived from it. This raises consent and privacy questions for adolescents (NDHGS v2, section 6) and is documented as requirements only.

## Section plan
- **Section 5, interoperability requirements:** identity, facility and worker identity, terminology, exchange standard, consent, audit, hosting. Numbered IR-01 onward, each tied to an NDHGS v2 clause where one exists, and marked "gap" where the sources are silent.
- **Section 6, reference architecture:** one diagram of the components and the two flows, plus a responsibilities table.
- **Section 7, FHIR approach:** which resources and where profiling is needed; terminology choices and their licence implications (SNOMED CT needs a licence check before use); what the demonstration proves and what it does not.

## Decisions for the author
1. Include the individual flow as a design, or keep the package to the aggregate flow only? Recommended: include it as design, demonstrate only the aggregate flow.
2. Demonstration target: a public FHIR test server with synthetic data only. Public servers are visible to everyone, so nothing but clearly synthetic records may be sent.
