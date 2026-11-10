# CLAUDE.md

Persistent instructions for Claude Code in this repository. Read this at the start of every session.

## Project
Independent portfolio prototype: an adolescent mental health reporting system configured in DHIS2, with an adoption-and-use monitoring framework. It demonstrates digital health architecture, data exchange through a web API, and monitoring and evaluation (M&E) of a digital intervention. It is NOT affiliated with or endorsed by WHO, UNICEF, the DHIS2 team or any ministry of health.

Originally a companion to the CAMH accountability tracker (separate repository, https://github.com/sheenashah81/camh-accountability-tracker). This project is separate and shares no code with it.

## Revised scope (decided 2026-11-07, supersedes the data approach and planned deliverables below where they differ)
Primary case: Sri Lanka. Use case: adolescent mental health routine reporting. Centrepiece: interoperability, meaning a requirements and architecture package (registries, terminology services, FHIR-based exchange) with a small FHIR demonstration using synthetic data only. Supporting: situation analysis of Sri Lanka from public sources, M&E framework, and the DHIS2 build with real open indicators. Suicide mortality and population 0-14 are dropped. Indicators: SP.ADO.TFRT, SE.SEC.ENRR, SH.STA.BRTC.ZS, SH.STA.ANVC.ZS (all World Bank, CC BY-4.0, recorded in `data/licence-check.md`). The existing DHIS2 build (8 countries, earlier indicators) is to be rebuilt for Sri Lanka. Never state in shareable files that the project is an application to any role; no UNICEF logos or claims of affiliation.

## Data approach (decided 2026-11-05; countries and indicators superseded by the revised scope above)
Real, open, country-level indicators, each with a citation, source URL, licence check and "retrieved on" date, as in the CAMH tracker. Organisation units: a global root with the tracker's eight countries below it. Candidate indicators: suicide mortality and population 0-14 (WHO via World Bank, CC BY 4.0, already held in the tracker repo) and antenatal care coverage. Facility-level reporting does not exist as open data, so the perinatal mental health clinic reporting form (data elements, validation rules, user roles) is a labelled design with no invented values. The public DHIS2 demo (Sierra Leone training database, generated numbers) is used only for configuration practice; its figures are never presented as real.

Licence status for antenatal care (checked 2026-11-05): World Bank SH.STA.ANVC.ZS "Pregnant women receiving prenatal care (%)", CC BY 4.0, sources UNICEF and DHS Program, 1984-2021: confirmed on the indicator page. WHO GHO "antenatal care coverage, at least four visits": custom WHO terms read; only minimal alteration allowed, so not used. UNICEF Data Warehouse: statements conflict (CC BY 3.0 IGO vs CC BY-NC 3.0 IGO), not used until read directly. Decision: the antenatal care indicator comes from the World Bank series only. Record each check in `data/licence-check.md`.

## Ground rules
- Real data only where its licence is confirmed and recorded. Anything illustrative (for example form examples) is labelled "illustrative" in the data and on screen. Never use real patient or personal data, real facility names presented as real reporting, or official logos.
- Never claim a deployed system, a national rollout, or a real health information exchange (HIE). The data exchange part is a small demonstration of two systems sharing data through a standard interface.
- Build on the public DHIS2 demo (https://play.dhis2.org) first; it resets periodically, so every configuration step is recorded in `docs/` (screenshots in `evidence/`, exported metadata in `data/`) so it can be rebuilt.
- Record limitations honestly, including which parts are simulated.
- Check licences before adding any dataset or asset. DHIS2 is open source (BSD-3-Clause); note versions used.

## Stack
DHIS2 (public demo, later optionally a local Docker instance) · DHIS2 Web API · Python scripts for API access and a data view · Markdown docs.

## Planned deliverables (revised 2026-11-07)
1. Requirements and architecture package for adolescent mental health information exchange in Sri Lanka (outline: `docs/requirements-architecture-outline.md`). Centrepiece.
2. FHIR demonstration with synthetic data (`scripts/`).
3. Situation analysis of Sri Lanka from public sources.
4. System design (`docs/system-design.md`) and DHIS2 build with real open indicators.
5. M&E framework for the tool (`docs/me-framework.md`): adoption, data quality and use indicators, collection methods, review steps for any AI-assisted summary.
6. Case study write-up and one-page summary.

Workflows: `docs/workflow.md` (DHIS2 indicator build) and `docs/workflow-interoperability.md` (requirements, architecture, demonstration).

## Working conventions
- Work in small, reviewable steps: one task at a time, verified before the next.
- Write all shareable material (README, docs, commit messages, comments) in a confident, professional voice.
- ALWAYS update the "Current status" section of this file, and `docs/progress-log.md`, as part of every completed task, before committing, so nothing is lost between sessions.
- Keep `docs/progress-log.md` up to date: what was built, how it was verified, what is next.
- Identify missing information instead of inventing it.

## Git
Commit after each completed task with a short imperative summary line. Commit trailer: `Co-Authored-By: Claude <noreply@anthropic.com>`. The repository is on GitHub at https://github.com/sheenashah81/dhis2-mh-reporting-prototype, PRIVATE since 2026-11-10 (created on the author's request). After every completed and committed task, run `git push`. Never change visibility (private/public) or add collaborators without the author's explicit approval. Never commit credentials, API tokens or `.env` files.

## Structure
`docs/` design, framework and progress log · `evidence/` screenshots · `data/` exported DHIS2 metadata and illustrative data · `scripts/` API and analysis scripts.

## Current status (updated 2026-11-10)
Decided 2026-11-07: Sri Lanka, adolescent mental health, interoperability as the centrepiece (see Revised scope). Done: licences read and recorded for the four Sri Lanka indicators; `docs/system-design.md` v0.2 (indicators, adolescent clinic form with `AMH_` elements, 3 validation rules, 3 user roles); `docs/requirements-architecture-outline.md` draft 0.1; both workflows.

Old build, kept as is (decision 2026-11-07): local DHIS2 2.43.2.1 in Docker (`docs/local-setup.md`) still holds 1 root, 8 countries, 3 earlier data elements, 449 values, the earlier dashboard and the hand-built Kenya/Nigeria chart. Not deleted: it proves the scripts and workflow work. The Sri Lanka build is added alongside it, and the old dashboard is labelled as an earlier build when it is next edited. Sierra Leone demo: used only for exploration; nothing was built there.

GitHub repository created (private) and pushed 2026-11-10. BUILD STARTED 2026-11-10: local HAPI FHIR 7.4.0 in Docker (`fhir/docker-compose.yml`, port 8090); synthetic data via `scripts/generate_synthetic_fhir.py` (writes `data/synthetic/`) and `scripts/load_fhir.py` (verified, localhost only). `scripts/derive_counts.py` done and tested (also fails when data is altered). DHIS2 data elements AMH_VISITS/AMH_SCREENED/AMH_POSITIVE/AMH_REFERRED created by the author and verified through the API (2026-11-10); organisation units built and verified 2026-11-10 (Sri Lanka LKA under root OID; clinics TESTFAC-A/B/C at level 3, codes match the synthetic FHIR data); monthly data set AMH_MONTHLY built and verified (4 elements, Monthly, 3 clinics); validation rules AMH_VR1-3 built by the author and verified; PIPELINE WORKS END TO END (FHIR -> derived counts -> DHIS2 import by code -> validation; scripts import_counts_dhis2.py and run_dhis2_validation.py; metadata exported). Tests (16, in `tests/`) and README done 2026-11-10. GitHub Actions workflow done and green 2026-11-10 (runner pinned ubuntu-24.04 for Python 3.9). The earlier dashboard exists only for the old World Bank indicators build; NO charts or dashboard exist yet for the AMH screening data: build one with the author next. Remaining: test rebuilding the Sri Lanka build on a fresh DHIS2 from `data/dhis2-metadata.json` (not yet verified), package sections 8-11, M&E framework, repository licence decision before publishing. Open cosmetic fixes by the author: rule 1 description text, rule 2 short name. Next build steps: configure DHIS2 for the AMH form together with the author (author does the clicks, assistant verifies through the API); then FHIR validation tests, GitHub Actions, README "verify in five minutes". Sections 1 to 7 of the package are drafted (section 7: FHIR resources, illustrative profile, identifiers and codes, MeasureReport to DHIS2 mapping, seven automated checks, limits) (section 6: Mermaid diagram, two flows A1-A3 and B0-B1, component responsibilities, five design choices) (section 5: 21 interoperability requirements IR-01 to IR-21 with basis and status, 6 gaps carried forward) in `docs/requirements-architecture-package.md` (12 functional requirements). Research started: `docs/research-sri-lanka.md` is the source register (source 2, a Regenstrief case study of the national Digital Health Blueprint, read in full on 2026-11-08; NDHGS v2, the Ministry of Health primary standard, also read: it specifies PHN, master patient index, facility and provider registries, NEHR with FHIR profile, ADX for aggregate data, SNOMED CT/ICD-10/ICPC-2, privacy and in-country hosting, but says nothing on mental health, adolescents or DHIS2; deployment status of these components is still unconfirmed). Key early finding: Sri Lanka appears to already have a 2023 Digital Health Blueprint, a FHIR-based national electronic health record (limited scope), facility and professional registries and DHIS2-based routine systems, so the package should connect to these, not propose building them (to confirm from primary documents). The claim "no open data on adolescent mental health service use" is NOT supported as written (survey data and institutional report statistics exist); use only the qualified wording in the register's "Claim under test" section. Mental health sources 2026-11-08: Mental Health Atlas 2020 Sri Lanka profile read (child and adolescent outpatient figures not reported); NIMH report links from search are broken, treat as unverified; WHO GSHS microdata terms read 2026-11-08: conditions do not fit an open repository, so not used (recorded in licence-check.md). Section 2 (country context) drafted 2026-11-08 from sources read; open leads: Ministry of Health Annual Health Bulletin (download would not parse), a working NIMH report, Global Digital Health Monitor. Architecture outline for sections 5 to 7 is in `docs/architecture-outline.md`; author approved on 2026-11-10 a combined pipeline (synthetic adolescent records -> local Docker FHIR server -> monthly counts -> DHIS2) with automated tests that run on GitHub once published, and a zero-install check on the public HAPI test server using synthetic data only. Next: author reviews the sections; then add Sri Lanka and the four indicators to DHIS2 by script; then research sections 2 and 8, then write sections 5 to 7.

Still to do: Sri Lanka situation analysis; architecture and FHIR sections; FHIR demonstration script; M&E framework; boundaries and map (licence check first); case study PDF (case study 02 in ~/Documents/portfolio). Hosting a permanent public link is undecided.

Practical notes: the demo login is public and the local admin password is the DHIS2 first-start default unless the author changed it. Apps in DHIS2 2.43 are found through "Browse apps" in the nine-dot menu or at /apps/<name>. Never guess at DHIS2 screens: ask the author for a screenshot. Start Docker Desktop before `docker compose start`.
