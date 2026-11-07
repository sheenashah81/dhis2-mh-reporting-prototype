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

## Planned deliverables
1. System design: organisation unit hierarchy, data set, indicators, user roles, validation rules, dashboard (`docs/system-design.md`).
2. Data exchange demonstration: script reading the DHIS2 API and comparing with open indicator data (`scripts/`).
3. M&E framework for the tool: adoption, data quality and use indicators, collection methods, review steps for any AI-assisted summary (`docs/me-framework.md`).
4. Case study write-up and one-page summary.

## Working conventions
- Work in small, reviewable steps: one task at a time, verified before the next.
- Write all shareable material (README, docs, commit messages, comments) in a confident, professional voice.
- Keep `docs/progress-log.md` up to date: what was built, how it was verified, what is next.
- Identify missing information instead of inventing it.

## Git
Commit after each completed task with a short imperative summary line. Commit trailer: `Co-Authored-By: Claude <noreply@anthropic.com>`. The repository is local only until the user decides to publish; do not create a remote or change visibility without explicit approval. Never commit credentials, API tokens or `.env` files.

## Structure
`docs/` design, framework and progress log · `evidence/` screenshots · `data/` exported DHIS2 metadata and illustrative data · `scripts/` API and analysis scripts.

## Current status
Started 2026-11-05. Built and verified by 2026-11-06 (full order in `docs/build-sequence.md`): real open indicators with licences recorded (World Bank CC BY 4.0 only); local DHIS2 2.43.2.1 in Docker at http://localhost:8080 (`docs/local-setup.md`); 1 root and 8 country organisation units, 3 data elements, 1 yearly data set, 449 values; analytics tables; dashboard "Open indicators: prenatal care and mental health context" (3 visualisations and a sources text), confirmed rendering on screen; system design in `docs/system-design.md`.

Where we stopped: the author is building a Prenatal care chart for Kenya and Nigeria by hand in the Data Visualizer (hands-on practice): Data chosen; next Period (Yearly: 2014, 2015, 2020), Organisation unit (Kenya, Nigeria), Update, then save it and add it to the dashboard. Check the saved chart through the API afterwards.

Still to do: country boundaries and a map of prenatal care coverage (Natural Earth, public domain); user roles and validation rules for the clinic form design; monitoring and evaluation framework (`docs/me-framework.md`); data exchange script; case study PDF (as case study 02 in the separate portfolio project at ~/Documents/portfolio). Hosting a permanent public link is undecided (needs a paid server).

Practical notes: the demo login is public and the local admin password is the DHIS2 first-start default unless the author changed it. Apps in DHIS2 2.43 are found through "Browse apps" in the nine-dot menu or at /apps/<name>. Never guess at DHIS2 screens: ask the author for a screenshot. Start Docker Desktop before `docker compose start`.
