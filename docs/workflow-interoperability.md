# Workflow: requirements and architecture for an information exchange use case

A repeatable method for turning a health service reporting need into a requirements and architecture package with a small demonstration. It sits alongside `docs/workflow.md`, which covers the DHIS2 indicator build. To reuse it, replace the country and use case.

| Phase | Purpose | Output | Check before moving on |
|---|---|---|---|
| 1. Frame | Fix country, use case, audience and what will not be claimed | `CLAUDE.md` revised scope | States what is real, illustrative and simulated |
| 2. Context | Understand the country's health system and digital health landscape from public sources | Situation analysis (`docs/situation-analysis-lka.md`) | Every claim has a cited public source or is labelled "to research" |
| 3. Use case | Describe actors, steps and data flows | Use case section; clinic form design | Each data element has a meaning and an owner |
| 4. Requirements | Write numbered, testable functional and interoperability requirements | Package sections 4 and 5 | Each requirement traces to a use case step |
| 5. Architecture | Place components and flows against a reference architecture | One diagram and a component table | Every requirement is met by a named component |
| 6. Standards | Choose FHIR resources, profiles and terminology; check licences | Package section 7, `data/licence-check.md` | Terminology licences confirmed before use |
| 7. Demonstrate | Exchange synthetic data between two systems through a standard interface | Script in `scripts/`, run log | Round trip verified; data labelled synthetic |
| 8. Measure | Define adoption, data quality and use indicators for the tool | `docs/me-framework.md` | Each indicator has a definition, source and review step |
| 9. Review | Check claims, labels and licences before sharing | Checklist in the package | No implied endorsement; no real personal data |
| 10. Record | Keep status current and work reproducible | `docs/progress-log.md`, `CLAUDE.md` Current status | Both updated after every completed task |
