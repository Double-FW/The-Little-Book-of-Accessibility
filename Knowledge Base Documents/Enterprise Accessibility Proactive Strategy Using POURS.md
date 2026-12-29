---
title: Enterprise Accessibility Proactive Strategy Using POUR + S (Satisfaction)
description: Integrate accessibility and satisfaction into enterprise delivery and
  evidence.
document_type: enterprise strategy guidance
language: en-GB
status: unknown
document_id: DFW-LBA-DOC-010
canonical_repository: Double-FW/The-Little-Book-of-Accessibility
canonical_path: Knowledge Base Documents/Enterprise Accessibility Proactive Strategy Using POURS.md
canonical_url: https://github.com/Double-FW/The-Little-Book-of-Accessibility/blob/main/Knowledge%20Base%20Documents/Enterprise%20Accessibility%20Proactive%20Strategy%20Using%20POURS.md
metadata_revision: '2026-12-29'
repository_license: MIT
rag_source_id: S010
review:
  approval_status: unknown
license: NOASSERTION
---

# Enterprise Accessibility Proactive Strategy Using POUR + S (Satisfaction)

This knowledge base consolidates regulatory requirements, inclusive design principles, operational policy guidance and technical delivery practices into a single strategic framework for accessibility managers.

It is intentionally organisation‑agnostic and designed for use in any enterprise environment.

It draws on:

- European Accessibility Act Annex I functional requirements  
- EAA user group definitions 
- Inclusive design principles 
- Digital accessibility operational policy approaches 
- Mobile and platform technical guidance  
- Practical accessibility testing guidance 
- The four POUR principles

This document reframes them into a proactive management model.

---

# The Accessibility Management Model: POUR + S

Traditional accessibility frameworks focus on **POUR**:

- **Perceivable**
- **Operable**
- **Understandable**
- **Robust**

Double FW adds an outcome lens alongside WCAG's four principles:

- **Satisfaction**

Dissatisfaction can reveal barriers and may affect participation, trust or retention. People may also continue using a service because they have no practical alternative. Investigate rather than assume their response. Compliance alone does not establish a satisfactory experience.

Consider all five lenses when assessing experience. The additional outcome lens is called Satisfactory in the owning draft; Satisfaction is the name used here for the broader outcome perspective, not a fifth WCAG principle or a maturity criterion. Use [Principles](Principles.md) for the relationship between the lenses.

---

# Regulatory context and applicable duties

Identify the organisation, product or service, jurisdiction, operator role, dates and national implementing law before determining applicable duties. The European Accessibility Act's Annex I includes functional performance criteria covering use without or with limited vision or hearing, without colour perception or vocal input, with limited manipulation, strength, reach or cognition, minimising photosensitive seizure risk, and privacy. Their legal application and use as alternatives to specific technical requirements are conditional; they are not universal requirements for every service or employment situation.

Use the [official Directive, Annex I](https://eur-lex.europa.eu/eli/dir/2019/882/oj) and current national sources, and refer scope and legal conclusions to a competent human. The criteria are useful prompts for design across overlapping needs, not categories that define people. Consider complete tasks and comparable outcomes, including privacy and individual choice; an available alternative is not automatically equivalent.

### Questions managers should ask

- Who can perceive, understand and complete the relevant journey with their chosen tools and support?
- Where do methods impose extra effort, delay, disclosure or dependence?
- Which contexts are untested and who owns the next action?

---

# Inclusive Design as a Strategic Discipline

Inclusive design places people at the heart of the design process.

It is not about retrofitting adjustments. It is about:

- Removing barriers early
- Designing for variability
- Avoiding segregation
- Treating access as baseline, not optional

### Key Principle

Wheelchair access is not an upgrade. It is the base level. The same applies to digital access.

### Questions for Leaders

- Are we involving disabled participants in research?
- Do we identify barriers before build?
- Do we test early enough to avoid rework?
- Is accessibility framed as innovation rather than risk?

---

# Perceivable

Information must be available in ways users can process.

### Strategic Approach

Perception includes:

- Multi‑modal output (text, audio, graphics, sign language)
- Adequate contrast
- Scalable text
- Structured content
- Alternatives for non‑text media

Where relevant law applies, check its actual provisions and conditions. Independently of legal scope, consider how essential meaning reaches people through different sensory routes.

### Management Questions

- Are subtitles, audio description and transcripts provided where relevant?
- Does core information exist in accessible text format?
- Can content scale without loss?
- Are we testing with screen readers and magnifiers?
- Are colour choices independently understandable?

---

# Operable

Users must be able to control and navigate interfaces using different input methods.

### Operability Includes

- Keyboard access
- Touch targets of adequate size
- Alternative input methods
- Adjustable timing
- No keyboard traps
- Clear focus indicators
- Forgiving form behaviour

Mobile guidance reinforces platform standards and native control usage.

### Management Questions

- Can all tasks be completed without a mouse?
- Are touch targets large enough?
- Do animations have pause controls?
- Are time limits adjustable?
- Is focus visible and predictable?
- Do we suppress native accessibility features?

---

# Understandable

If users can perceive and operate an interface but cannot understand it, accessibility has failed.

Understandability overlaps heavily with usability and cognitive accessibility.

### Key Areas

- Logical navigation
- Consistent structure
- Clear labelling
- Predictable behaviour
- Error prevention and recovery
- Plain language

The EAA explicitly includes simplified operation for users with limited cognition.

### Questions Managers Should Ask

- Are processes linear and clearly signposted?
- Are error messages actionable and polite?
- Do we offer guidance before failure occurs?
- Is our language free of ambiguity?
- Do forms indicate required format clearly?

---

# Robust

Robust implementation supports compatibility with relevant user agents and assistive technologies; test and state the configurations covered. Future compatibility cannot be guaranteed.

### Robustness Requires

- Clean semantic code
- Adherence to open standards
- Compatibility with assistive technologies
- Support for platform-level accessibility settings
- Progressive enhancement

Policy models show accessibility must be embedded from the start and continuously improved.

### Questions for Technical Governance

- Are we using native components where possible?
- Do we test across browsers and devices?
- Do updates introduce regressions?
- Is accessibility part of our definition of done?
- Do we track accessibility defects over time?

---

# Satisfaction (an additional Double FW outcome lens)

A technical pass does not establish a satisfactory experience, and satisfaction does not cancel an unmet applicable requirement.

Satisfaction considers:

- Task success rates
- Time to complete
- Friction
- Confidence
- Trust
- Emotional response
- Activity inclusion

### Evidence-Based Accessibility

Accessibility testing guidance highlights the need for real user testing beyond automated checks.

Automated tools identify technical gaps, but usability must be validated by users.

### Questions to Ask

- Are disabled users completing tasks at similar rates?
- Is time-to-complete comparable?
- Are support calls higher for certain groups?
- Are complaints recurring?
- Would disabled staff choose to use our internal tools voluntarily?

Use these questions to identify possible issues; interpret task results and people's accounts in their context. A single answer or proxy is not a universal satisfaction finding.

---

# Embedding Accessibility in Governance

Accessibility should be:

- Considered from project inception
- Jointly owned by Product, Design and Engineering
- Supported by training and documentation
- Measured and reported
- Continuously improved

### Governance Controls

- Accessibility included in procurement
- Accessibility included in contracts
- Accessibility included in QA gates
- Accessibility included in leadership reporting
- Champions network across departments

### Management Questions

- Who owns accessibility at executive level?
- Do suppliers provide evidence beyond conformance claims?
- Is accessibility reported as a risk metric?
- Do we have segmented user data?
- Are improvements tracked longitudinally?

---

# Practical Testing Maturity Model

The following historical four-level testing profile is an illustrative discussion aid for the evolution of testing practice, not an organisational maturity scale. Levels are not assessment results, certification or a crosswalk to the [AI-Ready Accessibility Maturity Model](https://github.com/Double-FW/AI-Accessibility-Maturity-Model). For actual assessment planning, use [Accessibility Testing, Evaluation and Assurance](Accessibility%20Testing%2C%20Evaluation%20and%20Assurance.md), which defines complementary layers and evidence requirements; even an early-stage team needs appropriate manual, assistive technology and outcome evaluation.

| Level | Focus |
|-------|-------|
| Novice | Automated tools and awareness |
| Beginner | Heuristic review + limited testing |
| Intermediate | WCAG audit + assistive technology testing |
| Expert | Integrated user testing and regression control |

Choose tests based on applicable requirements, intended outcomes and the relevant technology, interaction methods and circumstances. For example, evaluate:

- Screen reader testing
- Magnification testing
- Keyboard-only testing
- Touch testing
- Cognitive walkthroughs

---

# From Compliance to Culture

Accessibility is not a checklist.

It is:

- A design philosophy
- A legal requirement where applicable duties have been established
- A quality benchmark
- A potential commercial advantage
- A contributor to staff experience and retention
- A potential trust driver

Inclusive design aims to improve environments across a range of needs. Establish actual outcomes and business benefits through evidence; access and applicable duties do not depend on proving a commercial benefit.

---

# The Accessibility Manager’s Strategic Checklist

## Strategy

- Is accessibility integrated into product strategy?
- Is there an executive sponsor?
- Are disabled users involved in research?

## Delivery

- Is accessibility part of Definition of Done?
- Are automated and manual tests paired?
- Are regressions tracked?

## Evidence

- Can we evidence comparable outcomes across relevant functional performance areas and contexts, and identify coverage gaps?
- Do we collect satisfaction data?
- Do we benchmark performance?

## Culture

- Are teams trained?
- Is accessibility celebrated as innovation?
- Are barriers treated as design failures, not user limitations?

---

# Closing Principle

Accessibility excellence is achieved when:

- Systems are Perceivable
- Interfaces are Operable
- Content is Understandable
- Code is Robust
- People can achieve what matters to them, with comparable opportunity, appropriate choice and effort, dignity and quality (Satisfaction).

Apply these lenses together as part of good design and continuing assurance. No single assessment establishes every person's experience or removes applicable obligations.



---

# Metadata: Attribution

- Author: Gareth Ford Williams
- Organisation: Double FW Ltd
- Country: United Kingdom
- Purpose: Provenance, attribution, rights management, and audit trail

## Supporting evidence and source scope

[POURS: access, experience and brand promise](https://github.com/Double-FW/POUR-for-Branding-Systems-and-CX/blob/main/POURS_Access_Experience_and_Brand_Promise.md) maintains the proposed Satisfactory outcome lens; [QA: assurance framework and execution model](https://github.com/Double-FW/QA_Accessibility_Testing/blob/main/Accessibility_Assurance_Framework_and_Execution_Model.md) distinguishes technical and manual evidence. [AI Accessibility Maturity Model: scope and authority](https://github.com/Double-FW/AI-Accessibility-Maturity-Model/blob/main/MODEL_SCOPE_AND_AUTHORITY.md) governs specialist maturity assessment. [W3C: Planning and Managing Web Accessibility](https://www.w3.org/WAI/planning-and-managing/) supports integrating accessibility through organisational web delivery, not a universal duty or an alternative maturity scheme. Use the existing EAA Annex I reference only within its applicable scope.
