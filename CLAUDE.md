# CLAUDE.md

Persistent instructions for Claude Code in this repository. Read this at the start of every session.

## Project
Independent portfolio prototype: an adolescent mental health reporting system configured in DHIS2, with an adoption-and-use monitoring framework. It demonstrates digital health architecture, data exchange through a web API, and monitoring and evaluation (M&E) of a digital intervention. It is NOT affiliated with or endorsed by WHO, UNICEF, the DHIS2 team or any ministry of health.

Companion to the CAMH accountability tracker (separate repository, https://github.com/sheenashah81/camh-accountability-tracker). This project is separate and shares no code with it.

## Ground rules
- All data is demo or illustrative and is labelled as such everywhere. Never use real patient or personal data, real facility names presented as real reporting, or official logos.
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
Started 2026-11-05. Nothing built yet. Next: explore the DHIS2 demo, then design the organisation unit hierarchy and data set.
