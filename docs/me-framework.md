# Monitoring and evaluation framework: adolescent mental health reporting, Sri Lanka

Draft 0.1, 2026-11-10. Independent portfolio prototype; not affiliated with WHO, UNICEF, the DHIS2 team or any ministry of health. This is a design for how a real deployment of the reporting tool in `docs/requirements-architecture-package.md` would be monitored. Nothing here describes a deployed system, and no figure in this document comes from real services.

## 1. Purpose and questions
The framework answers four questions about the reporting tool and the exchange behind it:

1. **Is it used?** Do facilities report, on time, and do reviewers act on the reports?
2. **Is the data good enough to rely on?** Complete, plausible, consistent between routes, and timely.
3. **Is the exchange working?** Do registries, codes and the derived counts behave as the architecture requires?
4. **Is it safe and fair?** Are adolescents' data protected, and does reporting cover all groups and places?

It does not measure whether adolescents' mental health improves. Reporting figures cannot show that, and the package makes no such claim (package section 11).

## 2. How the tool is meant to work
| Step | Result expected |
|---|---|
| Facilities screen adolescents and report four monthly counts (or the counts are derived from records) | Complete, timely facility reports |
| Validation rules and review catch errors | Counts are consistent and trusted |
| District and national staff see the figures | Figures are available when decisions are made |
| Staff use the figures | Screening and referral gaps are noticed and followed up |

The last step is the one reporting systems most often fail at, so use of data has its own indicators below.

## 3. Indicators
Targets and baselines are deliberately blank. They would be set with the Ministry from the first months of real reporting, not guessed. "DHIS2" in the source column means the figure is available from standard DHIS2 reports or the web interface for the data set; where a figure needs extra capture, it says so.

### 3.1 Adoption and use
| # | Indicator | Definition | Source | Frequency |
|---|---|---|---|---|
| U1 | Reporting rate | Facility reports received / facility reports expected, by month | DHIS2 reporting rates | Monthly |
| U2 | Timeliness | Reports received by the agreed deadline / reports expected | DHIS2 (completion date against deadline) | Monthly |
| U3 | Active reporting facilities | Facilities that reported in at least 10 of the last 12 months / facilities assigned the form | DHIS2 | Quarterly |
| U4 | Review completion | Reports approved or returned by the district reviewer within the agreed time / reports submitted | DHIS2 approval records | Monthly |
| U5 | Use of data (dashboard) | Number of distinct users who opened the dashboard in the period, by role | DHIS2 usage statistics | Quarterly |
| U6 | Use of data (decisions) | Documented actions in district or national meetings that cite the figures | Meeting minutes, short structured review | Quarterly |

### 3.2 Data quality
| # | Indicator | Definition | Source | Frequency |
|---|---|---|---|---|
| Q1 | Validation pass rate | Reports passing all three rules at first entry / reports entered | DHIS2 validation | Monthly |
| Q2 | Corrections | Flagged values corrected or confirmed with a note / values flagged | DHIS2 | Monthly |
| Q3 | Plausibility | Months where a facility's count departs from its own recent average by more than an agreed margin / months reported | DHIS2 outlier analysis | Quarterly |
| Q4 | Route agreement | Facility-months where counts derived from records equal manually entered counts / facility-months with both | DHIS2 and exchange log (once both routes run) | Monthly |
| Q5 | Data verification | Counts in a sample of facility registers or records that equal the reported counts / counts checked | Periodic field check | Twice a year |

### 3.3 Exchange and system
| # | Indicator | Definition | Source | Frequency |
|---|---|---|---|---|
| X1 | Identifier match | Records whose facility identifier matches the facility registry / records received | Exchange log | Monthly |
| X2 | Code validity | Screening and referral codes in the agreed code list / codes received | Exchange log | Monthly |
| X3 | Exchange success | Exchanges completed without error / exchanges attempted | Exchange log | Monthly |
| X4 | Availability | Time the reporting system and exchange route were available / time expected | Hosting monitoring | Monthly |
| X5 | Individual data kept out of the reporting system | Individual-level adolescent records found in DHIS2 (target: none) | Periodic audit | Quarterly |

X1 to X3 depend on an interoperability layer and registries that the sources do not confirm exist (package section 5, gaps). Until they do, only U, Q and X5 can be tracked.

### 3.4 Equity, safeguarding and service
| # | Indicator | Definition | Source | Frequency |
|---|---|---|---|---|
| E1 | Coverage by place | Reporting rate (U1) shown by district and facility type, so gaps in rural or small facilities are visible | DHIS2 | Quarterly |
| E2 | Sex and age bands | Whether the counts can be shown by sex and age band, and whether those breakdowns are complete (disaggregation is an open question in the package) | DHIS2 | Annually |
| E3 | Small-number handling | Outputs shown below the agreed small-number threshold / outputs released (target: none) | Output review | Quarterly |
| E4 | Access review | Users with access beyond their role or organisation unit found in the review / users reviewed | DHIS2 user audit | Twice a year |
| E5 | Cascade shares | Share of first visits screened; share of those screened who screen positive; share of positives referred | DHIS2 | Monthly |

E5 describes service activity, with definitions shown beside each figure (FR-11). A low or high share is a prompt for questions, not a finding about quality.

## 4. Collection and review
- **Routine:** U1 to U5, Q1 to Q4, E1 and E5 come from DHIS2 with no extra data capture.
- **Reviews:** a monthly data-quality review by the district reviewer; a quarterly review at national level that looks at U, Q, X and E indicators together and records actions; a twice-yearly verification visit (Q5) and access audit (E4).
- **Responsibilities:** who owns each review is for the Ministry to decide; the framework assumes a named owner for each.
- **Learning:** at each quarterly review, a short note records what the figures prompted and what was changed. This is the evidence for U6.

## 5. Review steps for any AI-assisted summary
If a language model is used to draft a summary of dashboard figures (for example a monthly narrative), these steps apply before anything is shared:

1. **Input is aggregate only.** Only figures already visible on the dashboard are given to the tool. Individual records and facility-level figures below the small-number threshold (E3) are never given.
2. **Every number is traced.** A named person checks each figure in the summary against DHIS2 and corrects or deletes any that does not match.
3. **No causes and no recommendations beyond the data.** The summary describes what the figures show; statements about why, or about quality of care, are removed unless backed by a source the reviewer can cite.
4. **Definitions kept.** Each rate is stated with its numerator and denominator.
5. **Small numbers and identification.** The reviewer checks that nothing in the text could identify an adolescent, a clinician or a small facility.
6. **Human approval and labelling.** The reviewer signs it off; the shared version says it was drafted with AI assistance and checked by a named role.
7. **Record.** The date, the input figures, the tool used and the reviewer are kept with the summary, so an error can be traced.
8. **Stop rule.** If more than a few corrections are needed in one summary, the draft is discarded and written by hand, and the reason is noted for the next review.

## 6. Evaluation (beyond monitoring)
Monitoring cannot show whether the tool improves anything. A fuller evaluation would need a comparison (for example staged rollout across districts, comparing districts that started earlier with later ones) and outcome measures that this reporting does not collect. It would be designed with the Ministry and an ethics review, and is out of scope for the prototype.

## 7. What the prototype shows
The synthetic demonstration lets some of these indicators be computed on synthetic data: for example the validation pass rate and the cascade shares (Q1, E5), and the agreement between derived and expected counts, which stands in for Q4. None is a result about real services. Indicators that need real users, real reporting dates, an exchange log or field checks (U2 to U6, Q3, Q5, X1 to X4, E1 to E4) cannot be shown.

## 8. Limits and open questions
- The indicator definitions are a design proposal; the Ministry and service managers would need to agree, change or drop them.
- DHIS2 features named here (reporting rates, completion dates, approval, usage statistics, outlier analysis) are standard DHIS2 functions as understood by the author; each should be confirmed on the version in use before the indicator is relied on.
- Deadlines, thresholds, margins and sample sizes are not set. They are decisions for the country team.
- Whether Sri Lankan guidance on adolescent mental health reporting indicators exists was not found (package section 8).
