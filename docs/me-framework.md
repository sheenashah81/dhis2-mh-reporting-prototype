# Monitoring and evaluation framework: adolescent mental health reporting, Sri Lanka

Draft 0.3, 2026-11-11. Independent portfolio prototype; not affiliated with WHO, UNICEF, the DHIS2 team or any ministry of health. This is a design for how a real deployment of the reporting tool in `docs/requirements-architecture-package.md` would be monitored. Nothing here describes a deployed system, and no figure in this document comes from real services.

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
| E6 | Adolescent and caregiver feedback | Whether adolescents or caregivers are asked, in a way suited to their age and with their agreement, what they think of the screening and referral they received, and how many views were gathered and acted on (design only: gathering it would be an evidence activity involving children on a sensitive topic, so it needs independent ethics review, guardian consent and adolescent assent first; see section 8) | Periodic structured feedback | Annually |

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
8. **Ethics status.** UNICEF's 2026 policy lists the use of AI to determine or interpret results among the features that make an evidence activity high risk (section 8). A routine monthly narrative of monitoring figures is probably not such an activity, but that is for a designated ethics lead to decide, not the author. These steps apply either way, and if the use widens beyond describing routine counts, the question goes to that lead before it proceeds.
9. **Stop rule.** If more than a few corrections are needed in one summary, the draft is discarded and written by hand, and the reason is noted for the next review.

## 6. Evaluation (beyond monitoring)
It would follow the standards in sections 8 and 9: independence and impartiality, ethical review before any data is collected from or about adolescents, informed consent from parents or guardians and assent from adolescents where applicable, and results shared back. Monitoring cannot show whether the tool improves anything. A fuller evaluation would need a comparison (for example staged rollout across districts, comparing districts that started earlier with later ones) and outcome measures that this reporting does not collect. It would be designed with the Ministry and an ethics review, and is out of scope for the prototype.

## 7. What the prototype shows
The synthetic demonstration lets some of these indicators be computed on synthetic data: for example the validation pass rate and the cascade shares (Q1, E5), and the agreement between derived and expected counts, which stands in for Q4. None is a result about real services. Indicators that need real users, real reporting dates, an exchange log or field checks (U2 to U6, Q3, Q5, X1 to X4, E1 to E4) cannot be shown.

## 8. Alignment with public UN and UNICEF standards
A project that reports on children's and adolescents' health should be read against the public standards that United Nations bodies apply to this kind of work. The table lists what was found and read in the sources named, and how the framework responds. It is a self-check by the author, not a claim of compliance or of any association with the bodies named.

| Standard (public source) | What it requires or says | How this framework responds | Gap |
|---|---|---|---|
| Convention on the Rights of the Child (UNICEF text), Articles 3, 12, 16, 24: best interests as a primary consideration; the child's right to express views; no arbitrary or unlawful interference with privacy; the highest attainable standard of health | Rights framing for every action involving children | Aggregate-only reporting and small-number rules protect privacy (X5, E3); feedback indicator E6 reflects the right to be heard; equity indicators E1, E2 reflect the right to health for all groups | No adolescent was consulted in this design; E6 is a proposal only |
| UN Principles on Personal Data Protection and Privacy (UN High-Level Committee on Management, 11 October 2018; non-binding) | Includes proportionality and necessity, retention limits, accuracy, confidentiality, security, transparency, transfers to third parties, accountability, and risk-benefit assessment through the data cycle | Only four counts collected; individual records kept out of DHIS2 (FR-12, X5); access review (E4); AI-summary steps (section 5). Retention periods and transfers to third parties are not yet specified | A written data protection impact assessment, retention rule and transfer rule are needed before any real deployment |
| UNICEF Policy on Ethics in Evidence Activities Involving People as Participants or Subjects (POLICY/OSE/2026/001, version 1.0, issued and effective 15 May 2026; status public). It supersedes the 2021 procedure, which still governs activities already under way for 18 months | READ IN FULL (text supplied by the author). Applies to evidence activities undertaken or supported by UNICEF, including partners and vendors. An evidence activity involves people as participants and systematic data collection to generate new knowledge: research, evaluation, polls, surveys and programme monitoring; it excludes consultations and data needed directly for programme delivery or routine operations (2.8). Principles: benefit, non-discrimination, do no harm, respect, fairness, integrity, accountability (4.1). Requires a contextual risk assessment (4.3), data minimisation and attention to re-identification and group-level (categorical) privacy (4.12), a documented data management plan (4.11.5), a data processing agreement when obtaining data from gatekeepers or working with partners (4.11.4), consent from a guardian and assent from the child (4.16 to 4.19), sharing results back with the community (4.10), participatory approaches including young people (4.9), accessible design (4.8), and a way for participants to complain or give feedback (3.4.4.1). Independent ethics review is required for high-risk activities, which include collecting data from or by children, health data, sensitive topics (the annex lists reproductive, sexual and mental health), and use of AI to determine or interpret results (4.13, 4.14). Programme monitoring directly relevant to the programme activity assessed is excepted from the review requirement (4.13) | The design collects four aggregate counts and no individual data in DHIS2 (data minimisation, FR-12, X5); small-number and re-identification rules (E3); a record of who accessed data (E4); safeguards for AI-drafted summaries (section 5); E6 and any evaluation in section 6 are treated as high-risk activities needing ethics review, consent and assent; results are shared back through the review cycle (section 4) | A risk assessment, data management plan and data processing agreement are not written; no complaints or feedback route is designed for adolescents or caregivers; the related UNICEF Procedure on Ethics Review and the Policy on Personal Data Protection were not read; the author is not the person who decides whether a given activity is routine monitoring or an evidence activity |
| UNEG Norms and Standards for Evaluation (2016) | 14 norms, including utility, credibility, independence, impartiality, ethics, transparency, and human rights and gender equality | Section 6 follows independence, ethics and transparency; E2 supports sex-disaggregated analysis | Only the list of norms was seen, not their text |
| UNICEF Strategic Plan 2022-2025 and its results framework | Mental health and psychosocial well-being is one of 18 results areas; the framework has indicators at impact, outcome and output levels | No alignment of this framework's indicators to the plan's indicators has been made, because the indicator wording was not read | Read the results framework and decide whether any indicator here should map to it |

The UN Charter is the founding treaty of the United Nations. It does not set operational standards for a reporting tool, and this framework takes the instruments above as its working form: rights of the child, data protection and ethics in evidence work. The author may wish to confirm that reading.

## 9. Standards used in the evaluation section
Independence, impartiality, ethics and transparency (UNEG) and the ethics and consent requirements above guide section 6. Specific procedural steps are to be taken from the documents themselves.

## 10. Limits and open questions
- The indicator definitions are a design proposal; the Ministry and service managers would need to agree, change or drop them.
- DHIS2 features named here (reporting rates, completion dates, approval, usage statistics, outlier analysis) are standard DHIS2 functions as understood by the author; each should be confirmed on the version in use before the indicator is relied on.
- Deadlines, thresholds, margins and sample sizes are not set. They are decisions for the country team.
- The UNICEF ethics policy was read in full; the UN data protection principles, the UNEG norms and the UNICEF results framework were seen only through search summaries, and the policies the ethics policy refers to (personal data protection, safeguarding, ethics review procedure) were not read. Section 8 records what was seen.
- Whether Sri Lankan guidance on adolescent mental health reporting indicators exists was not found (package section 8).
