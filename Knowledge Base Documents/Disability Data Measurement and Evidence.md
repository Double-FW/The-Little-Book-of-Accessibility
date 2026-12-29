---
title: "Disability Data, Measurement and Evidence"
description: "Use proportionate ethical data and meaningful measurements to understand barriers, comparative outcomes, customer reach and organisational progress."
status: "draft"
language: "en-GB"
document_type: "data and evidence guidance"
audience: [programme managers, researchers, analytics teams, governance owners, AI and retrieval systems]
topics: [data ethics, functional needs, demographic estimates, evidence quality, outcome measurement, privacy, reporting]
license: "MIT"
review:
  approval_status: "not yet approved"
document_id: DFW-LBA-DOC-026
canonical_repository: Double-FW/The-Little-Book-of-Accessibility
canonical_path: Knowledge Base Documents/Disability Data Measurement and Evidence.md
canonical_url: https://github.com/Double-FW/The-Little-Book-of-Accessibility/blob/main/Knowledge%20Base%20Documents/Disability%20Data%20Measurement%20and%20Evidence.md
metadata_revision: '2026-12-29'
repository_license: MIT
rag_source_id: S026
---

# Disability Data, Measurement and Evidence

## 1. Measure what improves participation

The purpose of accessibility data is to understand barriers, service quality, opportunities for participation and outcomes, not to identify and track disabled people. Without meaningful evidence, decisions can reproduce assumptions; collecting more personal data is not a solution in itself.

The specialist [Ethical and Inclusive Use of Data Relating to Disabled People](https://github.com/Double-FW/Data_Ethics_and_Disability/blob/main/Ethical%20and%20Inclusive%20Use%20of%20Data%20Relating%20to%20Disabled%20People.md) prioritises equivalence while protecting privacy, autonomy, dignity and safety. It favours aggregate insight, proportional evidence and meaningful involvement over surveillance. This guide links data decisions to [programme management](Managing%20an%20Accessibility%20and%20Inclusion%20Programme.md), [inclusive research](Inclusive%20Research%20Participation%20and%20Co-design.md), [assurance](Accessibility%20Testing%2C%20Evaluation%20and%20Assurance.md), and [customer experience](A%20Strategic%20Approach%20to%20Inclusive%20Customer%20Experiences.md). It does not replace a data protection policy, statistical design or applicable law.

## 2. Identify the question, unit and population before collecting data

Ask what decision is needed, who is affected, which mechanism or outcome is at issue, what data could answer it and what the result could change. Define the unit (people, households, accounts, interactions, attempted tasks, services, defects or sessions), population, period, geography, task and relevant environment. Do not mix counts of people with counts of attempts. Consider who cannot enter the service, who uses alternatives, and who has not responded. Instrumented activity only describes the portion you can observe.

Separate these questions:

| Question | Data needed | Limit |
| --- | --- | --- |
| Who might benefit or be affected? | Compatible population and functional-needs evidence, audience definitions, exposure estimates. | Estimated opportunity or need is not observed exclusion, diagnosis or commercial return. |
| What barriers exist? | Technical evidence, complaints, qualitative research and task observations. | Evidence of a barrier may not estimate prevalence. |
| What outcomes are delivered? | Correct completion, information, effort, autonomy, dignity, confidence, satisfaction and recovery, with context. | A selected measure is not the whole experience or a normative result. |
| Is delivery capability improving? | Funded actions, owner, coverage, defects, retest, monitoring, participation and changes in outcomes. | Activity, maturity or policy adoption is not evidence of accessible experience. |

For each field establish purpose, necessity, least intrusive alternative, source/instrument, permitted access/use, risk and retention decision before collection. Use existing trustworthy aggregate evidence where suitable. Separate operational support or individual accommodation from research/analytics and do not repurpose individual support records merely because they exist.

## 3. Distinguish identity, functional need and context

Self-described identity, functional access need or preference and context of use answer different questions. Collect identity only when appropriate for a defined decision; make disclosure voluntary where suitable and do not force disclosure to receive access. Do not infer disability, diagnosis or preferences from feature use, assistive technology, speech, behaviour, account activity or task results.

Use the EAA Annex I Section VII areas as practical functional coverage questions where appropriate, preserving the distinctions between access without or with limited vision, colour perception, without or with limited hearing, speech, manipulation or strength, reach, photosensitive seizure risk and cognition. Evaluate privacy across every relevant access route. Use the [Double FW EAA customer outcomes guide](https://github.com/Double-FW/European-Accessibility-Act-EAA-Compliance-Approach/blob/main/guides/04-customer-outcomes-and-research.md) and [QA functional profiles and customer reach](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Persona_Led_Reporting/Functional_Profiles_and_Customer_Reach.md). This research adaptation is not a mandatory legal classification or a medical scheme. Confirm any legal applicability separately using the [regulatory evidence guide](Understanding%20Accessibility%20Regulation%20Compliance%20and%20Evidence.md).

Allow overlapping needs, alternative approaches, needs that vary with the task, no stated need, declined and missing responses. Environmental and situational constraints can affect anybody; do not count them as disability prevalence. The absence of a declared need is not evidence that someone has no need. Chosen access arrangements do not justify an enduring individual profile.

## 4. Estimate demographic and customer reach responsibly

The specialist [Accessibility Demographics estimation approach](https://github.com/Double-FW/Accessibility_Demographics/blob/main/methods/estimating-demographics.md) and [QA reach guidance](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Persona_Led_Reporting/Functional_Profiles_and_Customer_Reach.md) provide a method, not universal prevalence rates. Use compatible, dated, geography- and age-appropriate rates with definitions matching the actual functional threshold and population. Read the underlying evidence, denominator, question and exclusions. A diagnosis prevalence rate is not equivalent to a functional need, interaction preference or probability of a barrier; label an explicitly justified proxy scenario rather than present it as observed fact.

For disjoint customer strata with known unique people N_i and compatible rates p_i, an estimated count is the sum of N_i multiplied by p_i. Divide by the defined total unique customer base for an estimated proportion. Record assumptions about transporting population estimates to the actual audience, uncertainty, omissions and whether rates and denominators are comparable. Age-standardised rates are not direct headcount multipliers. If suitable evidence is absent, report not estimable.

Illustrative arithmetic only: a hypothetical audience with 6,000 people in one group and 4,000 in another, using invented scenario rates of 5% and 15%, yields 300 + 600 = 900 estimated people (9%). This is not actual population or customer evidence.

Functional groups may overlap. If A and B contain compatible observed counts, the number in either group is count A plus count B minus the intersection. Without intersection evidence, report bounds rather than adding estimates as unique people: at least the larger individual count and at most the smaller of the total population and the sum. Do not assume independence. Avoid equating exposure to a barrier with all people sharing a need; separately estimate task reach, actual exposure, incidence and outcomes. Market opportunity or avoidable service costs require independent assumptions and evidence; do not promise savings or revenue from demographics alone.

## 5. Measure the quality of experiences

Use the intended outcome and context to select measures, not whichever metric is most easily collected. The [Design Thinking meaningful measurement guide](https://github.com/Double-FW/Design_Thinking/blob/main/outcomes-and-evidence/measurement/meaningful-measurement.md) proposes complementary technical, behavioural, reported experience and equity evidence; the [IDSO guide](https://github.com/Double-FW/Design_Thinking/blob/main/outcomes-and-evidence/outcome-framework/service-outcomes.md) preserves the existing 20 outcome IDs in a draft migration. Use the owning frameworks in their stated scope rather than create a new score. Functional and emotional POUR+S, agentic LGIR+S, IDSO and technical criteria are distinct lenses.

| Measure | Definition to agree before collection | What to retain |
| --- | --- | --- |
| Reach and inability to start | Eligible people reaching or initiating a task divided by the relevant invited or eligible count; specify which. | Non-response, inaccessible entry, alternative channels, who remains unobserved. |
| Correct task completion | Confirmed correct outcome divided by task attempts; also show completion among all eligible entrants where available. | Incorrect, partial, abandoned, blocked and assisted outcomes separately; exact end state. |
| Information and comprehension | Evidence that people obtained relevant information and understood options, consequences and confirmation. | Method, neutral questions, missing information, actual and reported understanding. |
| Effort and time | Timing boundaries, active effort, elapsed time, waiting, interruptions, errors and recovery. | Distributions and incomplete tasks; preserve chosen assistance and forced dependence separately. |
| Access preferences and autonomy | Ability to use relevant chosen access strategy, control settings, refuse, revise, recover and choose support. | Scope, alternatives, actual behaviour and reported control; no diagnosis inference. |
| Confidence, dignity, trust and satisfaction | Clearly defined accessible questions about the process and intended experience. | Scale labels and direction, instrument version, counts, distributions, missing responses and explanations; not evidence of objective safety or compliance. |
| Continuing impact | Repeat journeys, support contacts, recovery, corrections and later outcomes. | Time window, attrition, comparable conditions, uncertainty and permission; not justification for indefinite tracking. |

Use ordinary research to understand actual brand values and satisfaction. Assess functional and emotional outcomes together; a customer may have completed a task at unreasonable effort or with loss of dignity. Ask about service process separately from satisfaction with its underlying outcome. No universal task-time or satisfaction target follows from these frameworks. Select thresholds before evaluation based on decision consequences, evidence, affected people and actual authority. Do not treat the sighted mouse-user route as a universal baseline.

## 6. Preserve denominators, uncertainty and comparative validity

A measurement record should include decision, exact metric/instrument/version, unit, numerator/denominator, eligible population, selection, sample, missing values and reasons if known, reporting interval, task, conditions, relevant segment definitions, estimate and uncertainty, method and limitations. Include abandoned attempts and inaccessible entry. Report the number of valid responses for each item, not the recruited total if some did not answer. Avoid combining different denominators or double counting overlapping groups.

For a fair comparison agree the same meaningful task and outcome, relevant familiarity, technology and context, independent expected end state, analysis plan and practically important differences. Select an appropriate design and sample for the planned inference. Use distributions and suitable uncertainty intervals when the evidence supports them. A statistically significant difference does not on its own establish practical importance, cause or representative sampling. A non-significant result is not proof of equivalence. Define a justified equivalence or non-inferiority margin and suitable method if claiming statistical equivalence. Do not invent missing variance from a mean and count. Before/after data alone cannot generally distinguish change from other influences.

Averages can conceal substantial disadvantage, especially for smaller or unobserved groups. Compare relevant segments where justified and safe; retain qualitative explanations, conflicting observations and limitations. A credible individual observation can justify remediation without a population estimate. The [deceptive patterns research and measurement guide](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation/blob/main/docs/Research_and_Measurement.md) and [EAA customer outcomes guide](https://github.com/Double-FW/European-Accessibility-Act-EAA-Compliance-Approach/blob/main/guides/04-customer-outcomes-and-research.md) explain the importance of denominators, unobserved exclusions and appropriate comparison. Neither prescribes a universal sample size or statistical threshold.

## 7. Protect data, privacy and choice

Collect the minimum necessary from the start. Aggregate at the earliest practical point, separate research/contact and access-arrangement details, use controlled storage, protect evidence, restrict access to purposes, and plan deletion or review. Pseudonymisation is not anonymisation. Small cells, combinations, quotations, identifiers and linked activity may allow re-identification. Review disclosure risk before sharing; aggregate or suppress sensitive breakdowns where necessary while preserving accountable action on the issue in restricted records. Do not infer that an unreported segment had no problems.

Do not assume third-party or off-estate collection, hashing, an accessibility feature event, aggregation, or use of a provider automatically makes data anonymous, lawful or safe. Review roles, actual data flows, provider retention, training/reuse, cross-service linkage, permissions and deletion. The [assistive technology data flows guide](https://github.com/Double-FW/Data_Ethics_and_Disability/blob/main/Assistive_Technology_Data_Flows_Risks_and_Review.md) supports this review. Participation consent, processing authority and authorisation of other uses are distinct. Obtain competent privacy review for the relevant jurisdiction and purpose.

The UK ICO's [special category data explanation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/special-category-data/what-is-special-category-data/) and [personal data guidance](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/personal-information-what-is-it/what-is-personal-data/what-is-personal-data/) illustrate why identifiable disability or health information, including some inferences, needs particular care and why pseudonymised data can remain personal data. Check current applicable law and authoritative advice with the competent owner. This guide is not legal advice and does not establish lawful basis, conditions, permissions or retention periods.

## 8. Use evidence for decisions, not composite compliance scores

The [corporate analysis and reporting models](Corporate%20Analysis%20and%20Reporting%20Models%20for%20Accessibility%20and%20Inclusion.md) provide examples of evidence-qualified measures, decision records and strategic reporting; the data safeguards in this guide apply to all five models.

Separate measures of activity, capability, delivered outcomes, technical conformance, economic estimates and public commitments. For example, training counts and resolved tickets may demonstrate activity; task observations and research help establish what changed for people. A maturity profile does not establish accessible experience and vice versa. Retain the evidence behind each claim, unresolved issues and actual owner.

A proposed reporting record for an outcome should state the exact scope and period, measure, results, uncertainty/missing people, qualitative and technical evidence, comparisons, current interpretation, proposed action, decision owner and review trigger. Report both progress and remaining barriers. If using IDSO, preserve its existing outcome IDs and owner-defined findings; if using EAA practitioner guidance, preserve separately the chosen outcome finding and requirement conclusion. Do not convert a composite score to a legal conformance percentage. Corporate reporting models and formal statements require separate analysis; use this guide for evidence quality, not a new corporate reporting schema.

Use [Accessibility Testing, Evaluation and Assurance](Accessibility%20Testing%2C%20Evaluation%20and%20Assurance.md) to connect observations to tests and findings, and [Understanding Accessibility Regulation Compliance and Evidence](Understanding%20Accessibility%20Regulation%20Compliance%20and%20Evidence.md) for claims. Escalate unresolved barriers, correct them and retest. Preserve old evidence and document why conclusions change.

### Illustrative example

A fictional service surveys 80 people who completed a task. It finds high reported satisfaction, but has no response from people unable to start. Support staff report repeated problems with an inaccessible verification route. The satisfaction result describes respondents only. Commission accessible research across the entry and recovery routes, obtain independent technical observations, define the eligible population and task attempts, and report what cannot be estimated. Do not count the missing users as satisfied or use the survey to claim conformance.

## 9. AI, evidence and knowledge governance

The [CUSTOMER RESEARCH FRAMEWORK](https://github.com/Double-FW/Data_Ethics_and_Disability/blob/main/CUSTOMER%20RESEARCH%20FRAMEWORK.md) proposes possible outputs such as personas, knowledge graphs and training data. These are formats, not permission for processing or reuse. The data ethics framework and purpose-specific approvals constrain them. A model may aid analysis of appropriately authorised evidence and construct explicitly bounded, statistically supported collective summaries as described in [inclusive research](Inclusive%20Research%20Participation%20and%20Co-design.md); generated opinions are not survey responses. Do not use a model to infer disability, fabricate counts, assign individual risk or make consequential decisions. No raw participant data, restricted links, disability registers or individual transcripts belong in a public repository, RAG corpus or Hugging Face export.

This guide is aligned editorially with the [Double FW constitutional principle registry](https://github.com/Double-FW/Terminology-and-Principles/blob/7aab575f9d2b577ebe9d338bfee5d3fbadd193a5/governance/PRINCIPLE_REGISTRY.md) v1.0.0 in review, particularly P-001–P-005, P-101–P-105, P-201–P-205 and P-301. Treat source scope, evidence provenance, uncertainty and actual decision rights as first-class information. Linked materials may have distinct statuses and licences; retrieve current versions separately. No actual customer dataset, prevalence rate, validated instrument, legal advice or organisational approval is supplied.

### Reviewed specialist revisions

The linked specialist sources were inspected at these revisions on 28 December 2026; the section links above route to the current repositories. Check changes since review.

- [Accessibility_Demographics](https://github.com/Double-FW/Accessibility_Demographics/tree/a1c60337fa3a3102507a23f2208b33d7164a2337) — reviewed revision `a1c60337fa3a3102507a23f2208b33d7164a2337`.
- [Data_Ethics_and_Disability](https://github.com/Double-FW/Data_Ethics_and_Disability/tree/edbe677c0b7502a0c591355cbcbd2ee8d1b29fb8) — reviewed revision `edbe677c0b7502a0c591355cbcbd2ee8d1b29fb8`.
- [Deceptive_Patterns_and-Inclusive_Experience_Evaluation](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation/tree/76540418e09d9643856b4383eaa516afcab91da9) — reviewed revision `76540418e09d9643856b4383eaa516afcab91da9`.
- [Design_Thinking](https://github.com/Double-FW/Design_Thinking/tree/1a57a54da643eb21931fb84620d084d68a0ef6e5) — reviewed revision `1a57a54da643eb21931fb84620d084d68a0ef6e5`.
- [European-Accessibility-Act-EAA-Compliance-Approach](https://github.com/Double-FW/European-Accessibility-Act-EAA-Compliance-Approach/tree/99f5f9fca42f6b1203ad144402bdb321e20cf548) — reviewed revision `99f5f9fca42f6b1203ad144402bdb321e20cf548`.
- [QA_Accessibility_Testing](https://github.com/Double-FW/QA_Accessibility_Testing/tree/26ef770bceb2d4058601400051f806972293f000) — reviewed revision `26ef770bceb2d4058601400051f806972293f000`.
- [Terminology-and-Principles](https://github.com/Double-FW/Terminology-and-Principles/tree/7aab575f9d2b577ebe9d338bfee5d3fbadd193a5) — reviewed revision `7aab575f9d2b577ebe9d338bfee5d3fbadd193a5`.

**Source qualification for owner review:** the ethical framework’s aggregation sequence must not be interpreted as permission to collect unnecessary identifiers first. Minimise before collection, as the EAA research guide explicitly specifies. The demographic method remains exploratory and independent review is pending; example rates are not default estimates. Earlier timing bands are illustrative, not universal thresholds.

## Supporting evidence and source scope

[Accessibility demographic statistics and estimation methods](https://github.com/Double-FW/Accessibility_Demographics/blob/main/Accessibility_Demographic_Statistics_and_Estimation_Methods.md) supports scoped estimates with overlapping-group and uncertainty limitations. [Assistive technology data flows, risks and review](https://github.com/Double-FW/Data_Ethics_and_Disability/blob/main/Assistive_Technology_Data_Flows_Risks_and_Review.md) addresses exposure through actual technology or service flows. [W3C: Involving Users in Evaluating Web Accessibility](https://www.w3.org/WAI/test-evaluate/involving-users/) reinforces study scope and qualified findings; it does not establish legal permission to collect data.
