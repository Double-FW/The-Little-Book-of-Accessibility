---
title: "Accessibility Testing, Evaluation and Assurance"
description: "Plan proportionate technical assessment, experience evaluation and evidence-led release and improvement decisions throughout delivery."
status: "draft"
language: "en-GB"
document_type: "assurance guidance"
audience: [programme managers, delivery teams, accessibility specialists, researchers, AI and retrieval systems]
topics: [risk-based assessment, technical conformance, comparative experience, evidence, remediation, release decisions]
license: "MIT"
review:
  approval_status: "not yet approved"
document_id: DFW-LBA-DOC-024
canonical_repository: Double-FW/The-Little-Book-of-Accessibility
canonical_path: Knowledge Base Documents/Accessibility Testing, Evaluation and Assurance.md
canonical_url: https://github.com/Double-FW/The-Little-Book-of-Accessibility/blob/main/Knowledge%20Base%20Documents/Accessibility%20Testing%2C%20Evaluation%20and%20Assurance.md
metadata_revision: '2026-12-29'
repository_license: MIT
rag_source_id: S024
---

# Accessibility Testing, Evaluation and Assurance

## 1. Start with what people need to achieve

Assurance is an ongoing process of establishing whether the organisation delivers its commitments, not a final-stage audit or a collection of pass rates. Start with the person, the purpose of the service, the tasks and decisions that matter, the actual value offered, and the barriers or consequences if access fails. Include people unable to enter a journey as well as those who finish it.

Accessibility testing examines specified conditions; evaluation investigates the quality of outcomes and experience; assurance brings relevant evidence, scope, limitations, counter-evidence and accountable decisions together. A technically conforming implementation, a positive experience report and an approved release are different things. None independently demonstrates an inclusive experience for everyone.

Use the [programme guide](Managing%20an%20Accessibility%20and%20Inclusion%20Programme.md) for ownership, prioritisation and funding, [Principles](Principles.md) for functional, emotional, cognitive and agentic lenses, and the [regulatory evidence guide](Understanding%20Accessibility%20Regulation%20Compliance%20and%20Evidence.md) for applicability and formal claims. This document coordinates methods; it does not replace a specialist test inventory, normative standard or approved local release process.

## 2. Plan assessment throughout delivery

It is not good enough to audit shortly before a release when there is too little time or budget to address findings. Arrange assessment at the point when it can influence a decision and repeat when relevant conditions change.

| Point in delivery | What to do | What the evidence supports |
| --- | --- | --- |
| Discovery and requirements | Identify intended outcomes, people and contexts, applicable requirements, high-consequence tasks, dependencies and existing barriers. Involve people; define scope and expected outcomes. | A justified evaluation plan and prioritised questions, not a result. |
| Design and procurement | Evaluate alternative concepts, prototypes, content and patterns; obtain supplier evidence for actual configured journeys. Include access preferences, error recovery and support. | Early identification of barriers and evidence needs; prototypes do not prove final implementation. |
| Implementation | Test components, states and integration as work proceeds. Use known positive and negative fixtures, repeatable regression checks and manual assessment. | Evidence about the implemented version and observed conditions. |
| Pre-release | Reconcile relevant requirements, complete journey coverage, outstanding defects, user evidence, untested scope and retest. | A bounded assurance record for the authorised decision maker. |
| Operation and change | Collect accessible feedback, observe support and recovery, test fixes and re-evaluate affected journeys after changes to content, dependencies, devices, models or policy. | Continued evidence within defined scope, not permanent certification. |

Plan capacity for correction and retest, including third-party integration and supplier updates. Risk-based selection determines effort and timing; it does not make applicable requirements optional. Use both structured representative sampling for coverage and targeted sampling for high-consequence or unusual states. Explain the scope, selection and what was not evaluated. For a formal conformance assessment follow the applicable standard and appropriate methodology; the [W3C WCAG evaluation methodology overview](https://www.w3.org/WAI/test-evaluate/conformance/wcag-em/) is a supporting resource, not additional WCAG requirements.

## 3. Combine the four technical assessment layers

The [Double FW Accessibility Assurance Framework and Execution Model](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_Assurance_Framework_and_Execution_Model.md) defines four complementary layers. They are not an automatic sequence to conformance. Use the specialist repository's canonical procedures, effective engine profile, applicability and evidence criteria.

| Layer | What to assess | What it cannot establish alone |
| --- | --- | --- |
| 1. Automated assessment | Defined rules and configured scans of accessible states, with exact engine/version, native results and scope. | Meaning, unvisited states, all criterion conditions, accessible interaction or complete conformance. |
| 2. Keyboard and focus assessment | Keyboard operation, focus order, visibility, bypass, escape and relevant state changes within agreed procedures. | All input approaches, semantic accuracy, assistive-technology output or full criterion assessment. |
| 3. Extended manual assessment | Remaining applicable criterion conditions and exceptions, including meaning, media, presentation, responsive behaviour, gestures, errors and complete processes. | Exhaustive access across all users or technologies without suitable scope and evidence. |
| 4. Assistive technology validation | Real observations with relevant browsers, devices, settings and assistive technologies on full tasks and states. | Universal compatibility, lived experience or conformance for untested combinations. |

The initial axe-core and keyboard plan implements selected parts of layers 1 and 2, not a full WCAG assessment. Confirm remaining conditions using the [coverage matrix](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/WCAG_2.2_Coverage_Matrix.md) and [gaps register](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/WCAG_2.2_Coverage_Gaps_and_Extended_Assessments.md). Preserve the intended coverage classifications: direct, substantial, partial, incidental, not covered and outside scope. They describe assessment capability, not completed tests, percentages or conformance. Outside scope does not mean not applicable.

For mobile and other platforms, use relevant native and web methods, the current [Mobile First guide](Mobile%20First%20Accessibility%20UX%20Design%20Requirements%20and%20Testing%20Approaches.md) subject to its pending review, and verify applicable platform and normative requirements separately. For a WCAG claim use the actual [WCAG standard](https://www.w3.org/TR/WCAG22/) and relevant level, complete pages/processes, accessibility-supported use and non-interference conditions. Do not convert a mapping to a claim that a criterion passed.

## 4. Evaluate experiences as well as technical conditions

Technical evidence is necessary for technical requirements but does not describe everything that happens to people. Use the [QA and comparative evaluation evidence map](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/QA_and_Comparative_Evaluation_Evidence_Map.md) and [inclusive research guide](Inclusive%20Research%20Participation%20and%20Co-design.md) to establish complementary evidence.

- Observe whether people can reach, understand, correctly complete and confirm the intended outcome with their chosen access approach, including recovery, support and handoffs.
- Compare alternatives on actual task, access strategy, familiarity, context and material value. Chosen assistance is different from dependence forced by a barrier.
- Measure effort, time, comprehension, autonomy, privacy, confidence, trust, dignity and satisfaction alongside completion. Positive satisfaction cannot erase a failed requirement; an efficient but incorrect outcome is not success.
- Include people who are unable to start, abandon, or use another route. Include evidence of serious individual exclusion even if population prevalence is unknown.
- Use appropriate comparative methods and define measures before collecting data. Do not require identical interaction or time; investigate material disadvantage in context. See [Disability Data, Measurement and Evidence](Disability%20Data%20Measurement%20and%20Evidence.md).

The [Design Thinking outcomes guidance](https://github.com/Double-FW/Design_Thinking/blob/main/outcomes-and-evidence/README.md) proposes a migration of the IDSO outcome dataset. Preserve its existing IDs and source status; select outcomes appropriate to the task. Use emotional POUR+S and LGIR+S where relevant without treating them as WCAG or interchangeable scores. The [EAA customer outcomes guide](https://github.com/Double-FW/European-Accessibility-Act-EAA-Compliance-Approach/blob/main/guides/04-customer-outcomes-and-research.md) is a draft delivery method, not proof of legal applicability.

### Agent-assisted testing and deceptive experiences

The [AAET testing and evidence guidance](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/guidance/Testing_and_Evidence.md) distinguishes requirements, tests, actual observations, findings and decisions. Select tests using their exact catalogue IDs, distinguish executable from proposed tests, and verify the independent expected state. Check what is available to the person, what the agent discovers, what the agent relays and what actually happens. A browser accessibility tree is not screen-reader output. A synthetic scenario or simulated reader response is not observed human experience. Challenge a test with misleading success and unavailable evidence; keep reliable failures even when another observation is missing.

The [Deceptive Patterns evaluation framework](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation/blob/main/docs/Framework.md) complements technical checks by examining the real choice, consequences, alternatives and ability to refuse or recover. Record observed mechanisms and outcomes without inferring intent, disability or a legal breach. Never ask participants to encounter a known dangerous or seriously exclusionary condition just to confirm a problem already supported by evidence.

## 5. Establish acceptance evidence independently of the implementation

Before a test, define the intended behaviour, independent expected condition or correct end state, relevant requirement or outcome, task, contributing component and observation method. Specify the actual scope, platform and configuration, sample, access approaches, states and limitations. Select the method that answers the question and use specialist test identifiers where available. Use synthetic accounts or safe test data, not production personal data, unless authorised with appropriate controls.

| Record | Minimum information |
| --- | --- |
| Requirement | Stable reference, source edition, applicable condition, expected behaviour/outcome, owner and decision status. |
| Test | Procedure ID and version, setup, task/state, expected result, method and scoped coverage. |
| Evidence | Actual dated observations, build, environment, configuration, assessor, relevant source span or protected evidence reference. |
| Finding | Interpretation of the evidence, applicable requirement and affected people/tasks, severity rationale, doubt and alternative explanations. |
| Action | Owner, design or implementation change, mitigation, retest criteria, escalation or review. |
| Decision | Actual authorised decision maker, scope, limitations, unresolved findings and rationale; distinct from all test results. |

Use the owning specialist method's status vocabulary. In the QA framework, `pass`, `fail`, `blocked`, `cannot_tell`, `not_tested`, `not_applicable` and `tool_error` distinguish execution outcomes; explain applicability. AAET has its own bounded pass, fail and inconclusive semantics. The EAA method also separates requirement conclusions from outcome findings. Do not invent a cross-method status or silently map incompatible labels. Unknown, blocked, incomplete, proposal-only and not tested are not passes. Preserve the native results and evidence; a dashboard must not obscure these.

## 6. Review findings and make accountable decisions

Classify a confirmed applicable WCAG defect separately from a best-practice finding, experimental observation or other outcome failure. Record the scope and consequence for people, root-cause hypotheses and uncertainty, rather than deriving severity solely from tool labels. Consolidate repeated instances of a shared component defect without losing affected journeys and observations. A fix is only confirmed after appropriate retest; do not overwrite the original failure.

A proposed release gate should address unmet requirements, significant experience barriers, high-consequence tasks, coverage gaps, mitigations, evidence quality and ability to recover. Establish actual decision authority and escalation in advance. Accepted risk remains an unresolved defect or exposure; acceptance does not change the test result or waive rights, standards or law. An exception within a standard needs its own applicable condition and evidence; a local organisational departure is different. Refer formal statements, ACRs and conformity claims to the [regulatory evidence guide](Understanding%20Accessibility%20Regulation%20Compliance%20and%20Evidence.md).

Report what is known and what requires further evaluation. Do not present a percentage of passed checks as accessibility or legal compliance. In continuing monitoring, investigate changes in actual journeys and complaints, prioritise serious barriers and arrange immediate alternative access while correcting the cause.

### Example (illustrative only)

A booking flow passes a configured automated scan. Manual review finds that returning from a payment error loses focus. A participant using their chosen technology can reach the confirmation but does not know whether a charge was made. Record the separate native results and scope. Observe the actual booking and payment state with authorised test data; investigate focus, messaging and recovery; correct and retest. A completed booking, a scan pass and someone's satisfaction report each answer a different question. Do not grant a release or assert conformance from this fictional example.

## 7. Sources, authority and review

The specialist [test-led delivery framework](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_Test_Led_Delivery_Framework.md), [assurance framework](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_Assurance_Framework_and_Execution_Model.md), and canonical test library govern the procedures and decision vocabulary within QA. The [AAET evidence guidance](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/guidance/Testing_and_Evidence.md) is review guidance for pilot methods. [W3C involving users in evaluation](https://www.w3.org/WAI/test-evaluate/involving-users/) independently supports combining user evaluation and technical assessment, with explicit study limitations; it does not confer authority on Double FW methods. W3C WCAG-EM is a supporting methodology, not an alternative standard.

This guide applies the [Double FW principle registry](https://github.com/Double-FW/Terminology-and-Principles/blob/7aab575f9d2b577ebe9d338bfee5d3fbadd193a5/governance/PRINCIPLE_REGISTRY.md) v1.0.0 in review, especially P-001–P-005, P-101–P-105, P-201–P-205 and P-301. Keep source status, actual evidence, assumptions and accountable human judgement visible. There is no actual execution, product result, consent, release approval, legal finding or deployed tool in this draft. Specialist links require separate retrieval and current-version verification.

### Reviewed specialist revisions

The linked specialist sources were inspected at these revisions on 28 December 2026; the section links above route to the current repositories. Check changes since review.

- [AAET---Agent-assisted-Accessibility-and-Experience-Testing](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/tree/ccb9d6111cc5303d07df8985d28264b0cccb96e9) — reviewed revision `ccb9d6111cc5303d07df8985d28264b0cccb96e9`.
- [Deceptive_Patterns_and-Inclusive_Experience_Evaluation](https://github.com/Double-FW/Deceptive_Patterns_and-Inclusive_Experience_Evaluation/tree/76540418e09d9643856b4383eaa516afcab91da9) — reviewed revision `76540418e09d9643856b4383eaa516afcab91da9`.
- [Design_Thinking](https://github.com/Double-FW/Design_Thinking/tree/1a57a54da643eb21931fb84620d084d68a0ef6e5) — reviewed revision `1a57a54da643eb21931fb84620d084d68a0ef6e5`.
- [European-Accessibility-Act-EAA-Compliance-Approach](https://github.com/Double-FW/European-Accessibility-Act-EAA-Compliance-Approach/tree/99f5f9fca42f6b1203ad144402bdb321e20cf548) — reviewed revision `99f5f9fca42f6b1203ad144402bdb321e20cf548`.
- [QA_Accessibility_Testing](https://github.com/Double-FW/QA_Accessibility_Testing/tree/26ef770bceb2d4058601400051f806972293f000) — reviewed revision `26ef770bceb2d4058601400051f806972293f000`.
- [Terminology-and-Principles](https://github.com/Double-FW/Terminology-and-Principles/tree/7aab575f9d2b577ebe9d338bfee5d3fbadd193a5) — reviewed revision `7aab575f9d2b577ebe9d338bfee5d3fbadd193a5`.

**Source qualification for owner review:** the QA coverage labels apply to their own assessment profiles, while AAET and EAA have different result semantics. Do not make an automatic crosswalk. The EAA research guide explicitly treats historical 20/50/100% timing bands as illustrations, not release thresholds. Apply this qualification wherever older timing examples are retrieved. No normative conflict has been resolved by rewriting a specialist source.

## Supporting evidence and source scope

[QA: assurance framework and execution model](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_Assurance_Framework_and_Execution_Model.md) owns the Double FW layered assurance model; [W3C: Involving Users in Evaluating Web Accessibility](https://www.w3.org/WAI/test-evaluate/involving-users/) supports combining participant evaluation and standards assessment and reporting study scope. These methods provide complementary evidence; neither a single layer nor a study represents every person or context.
