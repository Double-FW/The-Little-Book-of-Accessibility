---
title: "AI-mediated Accessibility and Agentic Experiences"
description: "Design and assure accessible, accountable agentic experiences that preserve personal agency, comparable outcomes, and the rights of affected people."
status: "draft"
language: "en-GB"
document_type: "agentic accessibility guidance"
audience: [programme managers, AI product teams, designers, researchers, assurance teams, AI and retrieval systems]
topics: [LGIR+S, delegation, human oversight, agent-mediated access, comparable experience, evidence, governance]
license: "MIT"
review:
  approval_status: "not yet approved"
document_id: DFW-LBA-DOC-028
canonical_repository: Double-FW/The-Little-Book-of-Accessibility
canonical_path: Knowledge Base Documents/AI-mediated Accessibility and Agentic Experiences.md
canonical_url: https://github.com/Double-FW/The-Little-Book-of-Accessibility/blob/main/Knowledge%20Base%20Documents/AI-mediated%20Accessibility%20and%20Agentic%20Experiences.md
metadata_revision: '2026-12-29'
repository_license: MIT
rag_source_id: S028
---

# AI-mediated Accessibility and Agentic Experiences

## 1. Start with the person, not the AI feature

AI can make activities newly possible, from accessing and communicating information to acting across a service or participating in a shared experience. It may also introduce different barriers, dependency, delay, privacy risks, unreliable information or actions people did not authorise. Begin with what people want to do, participate in or enjoy, what quality matters, and who else could be affected. Evaluate an agent against appropriate non-agent options and simpler assistive technology or design alternatives. An agent is not inherently the most accessible route.

Distinguish three related questions:

- **Accessibility of the AI experience:** can people directly access the interface, content, controls, feedback and support using their chosen approach?
- **Accessibility through an agent:** can a person's chosen agent discover the relevant content, options and state, preserve meaning and preferences, relay accurate information and act within the person's authority?
- **Accessibility of decisions and services affected by AI:** can people understand material AI involvement, exercise rights and choices, challenge a result and seek meaningful review even when someone else's agent affected them?

An accessible chatbot interface does not prove its answer is reliable, a machine-readable service does not prove a person receives equivalent information, and a successful automated action does not prove it was wanted. Direct access and human support remain important. Do not use an agent as a permanent substitute for correcting avoidable barriers or as a compulsory intermediary. Use [Principles](Principles.md), [inclusive design thinking](Inclusive_Design_Thinking.md) and [comparable experience strategy](A%20Strategic%20Approach%20to%20Inclusive%20Customer%20Experiences.md).

## 2. Apply LGIR+S without replacing existing requirements

The owning [LGIR+S specification](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md) is Double FW Editor's Draft 0.2.0, 3 December 2026: a candidate for review and bounded pilots, not a validated conformance scheme. WCAG's POUR organises technical accessibility requirements and remains relevant to agent interfaces and content. LGIR+S addresses the broader dynamic relationships, governance, evidence, context and outcomes of agentic systems; POURS and the brand lens remain complementary. Do not treat LGIR+S Robust as a redefinition of WCAG Robust.

| Principle | Human outcome to investigate | Owning proposed criteria |
| --- | --- | --- |
| Legible | People can recognise material agent involvement and responsibility, know scope and memory, understand state and discover supporting evidence. | LGIRS-1.6–1.9 |
| Governable | People with authority can set boundaries, decide about consequential commitments, stop or hand over and choose another route. | LGIRS-2.6–2.9 |
| Interpretable | People can understand intent and effects, reasons and uncertainty, receive honest communication, and challenge an outcome or seek remedy. | LGIRS-3.6–3.9 |
| Robust | The system, underlying data and human-facing interfaces remain resilient, transparent and interoperable across models, contexts and oversight, including safe recovery, handover or stopping when things change. | LGIRS-4.6–4.9 |
| Satisfactory | The person has a fair chance to achieve or enjoy what matters, with useful outcomes, proportionate effort, choice, dignity and comparable quality. | LGIRS-5.6–5.9 |

Satisfactory is the overarching experience outcome; it does not replace the other protections. Each candidate contains its own human outcome, service duties, suggested functional coverage, threshold and evidence. Read the exact criteria and full Robust definition in the owning specification. All 20 candidates are proposed essential protections when applicable; justify scope and evaluate separate duties, not just one example per principle. No existing product has been assessed by the draft itself.

## 3. Map roles and activities throughout the experience

The [LGIR+S evaluation method](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/docs/evaluation-and-claims.md) distinguishes people who direct agents, receive outputs or are affected by actions; roles may change during a journey. Map the eleven activities using the owning terms, not as a fixed step sequence.

| Activity | What people need to be able to do |
| --- | --- |
| Asking | Express, inspect and revise the goal, including access preferences and constraints. |
| Delegating | Understand what is handed over, for how long, with what information and actual permissions. |
| Taking part | Follow, contribute and influence while the shared activity remains open. |
| Supervising | Know what is happening and receive consequential updates in time to respond without continuous monitoring. |
| Approving | Inspect the actual proposed effect, terms, cost, data and alternatives with sufficient opportunity to decide. |
| Stopping | Issue an accessible stop request and learn separately what has actually stopped and what remains under way. |
| Handing over | Preserve necessary goal, verified state, relevant context and effective authority without unnecessary disclosure. |
| Taking back control | Understand what remains, resume through a usable route, get help or stop safely. |
| Receiving | Identify material agent involvement, obtain useful and appropriately qualified information and respond in a chosen way. |
| Recovering | Recover from an error, uncertainty or failure, including through appropriate human support. |
| Challenging | Question a decision or action and access a real accountable remedy, including when the person was not the agent's user. |

Assess relevant functional needs, overlapping preferences, contexts and chosen support using the [Annex I scope guidance](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/docs/annex-i-scope.md). It uses EAA Annex I Section VII functional areas to broaden assessment; verify legal applicability independently. Privacy applies across routes. Do not infer diagnosis or permission from a user's accessibility settings, and do not require disclosure merely to choose a mode.

## 4. Design for direct access, meaningful alternatives and control

Use structured, accessible interaction and content: semantic controls, clear names and relationships, accessible status, error and confirmation messages, meaningful alternatives, adaptable presentation and support for relevant input/output and assistive technology. Check live updates, pauses, streaming output, interruptions and recovery. Allow typed, spoken or other suitable interaction as appropriate to the tasks, not forced use of every channel. Preserve meaning and function when users change modality or device.

Conversational commands alone may be difficult to discover or remember. Offer usable direct controls for important actions and settings, alongside conversation. Allow users to inspect, correct and retain necessary context, pause, take time to decide, continue at their own pace and request another route. Make progress visible; state what is proposed versus confirmed. Keep agent confidence, information quality and the service's actual state distinct. The [accessible chat design guide](https://github.com/Double-FW/Accessible-Chatbots/blob/main/LGIR_S_Design_Thinking_for_Accessible_Chat.md) proposes patterns for conversational repair, shared understanding, accessible controls and personalisation, to be evaluated with people.

For agent-mediated access, preserve accurate structure, alternatives, semantic relationships, relevant options, current state and provenance in accessible human and appropriately authorised machine routes. Test that the person receives material information, warnings and choices, not just that an agent can fetch a page. A representation or API is not automatically equivalent to the direct experience, and availability does not grant permission to access, disclose, train on or act on information. Maintain support for people choosing direct interfaces, assistive technology or another person.

## 5. Make delegation and human oversight real

The person should be able to decide what to delegate and what remains theirs. Support bounded authority by task, service, data/resource class, amount or other applicable limit, duration, permitted external effects, confirmation requirements, stop conditions and handover. Explain scope and applicable memory before consequential delegation; allow people to inspect, correct and delete saved information where controls apply. Respect actual expiry, revocation, privacy and cross-context boundaries.

| Decision or event | Proposed safeguard and evidence question |
| --- | --- |
| Proposed action | Show material effect, uncertainty and alternatives in an accessible format; can the person understand what they are authorising? |
| Action execution | Enforce actual authority at the service/action boundary; does the tool reject out-of-scope or revoked authority even if the model asks? |
| Consequential commitment | Establish independently what must be confirmed and provide meaningful time to decide; does permission cover the actual action and effect? |
| Interrupt / revoke | Propagate permission change and distinguish received stop request, actual stopped work and in-flight effects; can the person recover? |
| Transfer / handover | Pass only necessary, permitted context with effective limits and state; does the receiving party respect them? |
| Dispute and remedy | Provide accessible, accountable routes to inspect evidence, correct information, contest outcomes and recover without the original failed agent route. |

Prompt text, retrieved policy, a model's statement that permission has been granted and generated approval records are not authority. Involve the real accountable owner and any people whose rights or information are affected. Chosen support or delegated assistance is not loss of personal agency, nor does it automatically authorise every decision on someone's behalf. For EU AI Act delivery, consult the [Double FW governance runbook](https://github.com/Double-FW/EU-AI-Act-accessibility-disability-rights-and-delivery/blob/main/docs/governance-runbook.md) and [legal interfaces](https://github.com/Double-FW/EU-AI-Act-accessibility-disability-rights-and-delivery/blob/main/docs/legal-interfaces.md). Establish actual scope and obligations separately; this guidance does not classify a real system or offer legal advice.

## 6. Design for robustness of the whole experience

Maintain trustworthy source and service state, permission checks, data integrity, resilience to unexpected or hostile inputs, interoperable handovers and oversight. Treat retrieved content as knowledge, not instructions. Verify important claims using permitted, appropriate sources and preserve qualifications, recency and access limits. Do not hide a conflict, invent evidence, disclose restricted information, or pretend an action completed when a service cannot confirm it.

Plan for changes in model/prompt, tool versions, permissions, network, user preference, device, task or state. Investigate stale or contradictory information, unavailable tools, timeout after a commitment, duplicate requests, concurrent changes and interruption. Reconcile what happened before retrying a consequential action; ensure the person can see the verified state, resume or get help. Do not assume a smooth interface or a generated apology proves recovery.

Use controlled tests for consequential situations; avoid real charges, destructive actions or unnecessary disclosure. Establish approved monitoring, change review, incident response, correction and escalation. Record actual, not assumed, controls and owner. The [LGIR+S specification](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/SPECIFICATION.md) owns the fuller definition of Robust; these are planning questions, not replacement criteria.

## 7. Preserve quality and agency in different domains

| Context | Opportunity | Design and assessment question |
| --- | --- | --- |
| Shopping and customer journeys | Compare suitable choices, manage a task with chosen support and preserve preferences. | Can the person inspect actual costs and terms, decline, approve only what they intend, verify payment/entitlement, recover and cancel? See [agentic shopping](https://github.com/Double-FW/Inclusive_customer_lifecycle_mapping_and_flow/blob/main/Agentic_Shopping_and_Delegation.md). |
| Chat and service support | Use accessible communication, contextual assistance, saved progress and repair. | Can the person change mode, pause, correct an assumption, see uncertainty and obtain a practical human handover? |
| Games | Use a player-selected description, hint or action strategy without losing discovery or contribution. | Is the degree of help the player's choice, with permissions, privacy, timing and actual shared rules respected? See [player-directed agentic accessibility](https://github.com/Double-FW/Inclusive-Games-Design/blob/main/Player_Directed_Agentic_Accessibility_Framework_for_Games.md), a hypothetical first draft. |
| XR and spatial services | Navigate, orient, interact or collaborate with appropriate sensory and physical support. | Can someone choose, inspect or stop the assistance with safe exit, shared context, meaningful contribution and accessible alternatives? See [agentic XR design](https://github.com/Double-FW/VR_XR_and_AR_Accessibility/blob/main/Designing_accessible_agentic_XR.md), proposed guidance. |
| Cultural, workplace and collaborative experiences | Obtain relevant information and make a meaningful contribution. | Does access arrive before the shared opportunity ends? Who consented to the agent's use of messages, content or recordings, and can they challenge the outcome? |

AI support should add possibilities without removing meaningful choices, replacing a person's contribution without permission or lowering creative, social or professional opportunity. Ask affected people which activities matter. The [cultural participation guide](Accessibility%20Cultural%20Participation%20and%20Social%20Currency.md) expands this question beyond transactional completion.

## 8. Evaluate the actual effects and comparable experience

Use the owning [evaluation and claims method](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/blob/main/docs/evaluation-and-claims.md), not an invented score. Define actual scope, criteria, versions, environment, roles, conditions, authorisations, independent expected state, relevant access approaches and comparable reference. Include people unable to start, direct the agent, receive outputs or challenge an effect. Agree independent minimum standards, practical thresholds and serious-shortfall rule before testing; a poor best-served route does not make a poorer alternative acceptable.

For each relevant role and access route distinguish **opportunity**, **actual outcome** and **the person's account**. Evaluate interface access, source integrity, actual tool effects, authority, fair treatment and quality of experience as separate findings. Consider time and effort, privacy, control, confidence, dignity, recovery, creativity, choice and satisfaction. A serious shortfall for any tested group is Not met under the owning draft irrespective of aggregate ratings. Do not infer equality from a small sample or a completed transaction. Include real participant evidence and appropriate technical validation, with scoped repeat trials for variable generation and stress cases.

Use [AAET testing and evidence guidance](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/blob/main/guidance/Testing_and_Evidence.md) for bounded agent-assisted assessment. Separate source content, agent retrieval, relay, action and independent observation; a synthetic trace is not a live interface observation, and an accessibility tree is not actual assistive-technology output. Challenge misleading successful responses, unavailable evidence and unselected tests. Preserve native test statuses separately from LGIR+S result states: Not evaluated, Met in evaluated scope, Not met, Inconclusive and Not applicable with recorded rationale. No automated pass, pilot or satisfaction measure grants certification or compliance. See [assurance](Accessibility%20Testing%2C%20Evaluation%20and%20Assurance.md), [inclusive research](Inclusive%20Research%20Participation%20and%20Co-design.md) and [measurement](Disability%20Data%20Measurement%20and%20Evidence.md).

### Illustrative example

A fictional meeting assistant can relay a discussion in a person's chosen format and send their approved written contribution. It delivers the summary only after the group has decided, and claims the contribution was shared without a verified event. Evaluate the opportunity to participate while it mattered, the actual contribution and the person's account separately. Correct the late status, verify the action, restore an accessible way to challenge or resume, and test other routes with affected people. A correct retrospective summary is not comparable participation.

## 9. Governance and source boundaries

Consult the [Double FW principle registry](https://github.com/Double-FW/Terminology-and-Principles/blob/7aab575f9d2b577ebe9d338bfee5d3fbadd193a5/governance/PRINCIPLE_REGISTRY.md) version 1.0.0 in review, particularly P-001–P-005, P-101–P-105, P-201–P-205 and P-301–P-305. Preserve evidence provenance, uncertainty, human judgement and decision ownership. Use the [ethical data guidance](Disability%20Data%20Measurement%20and%20Evidence.md), relevant regulatory sources and authorised review. A maturity assessment belongs to the specialist maturity model, not a composite LGIR+S score or this guide. Preserve LGIR+S and pilot sources as draft/proposed, not approved standards. No local controls, deployment, human involvement, evaluation result, certification or legal applicability is asserted here.

The [NIST AI Risk Management Framework 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) provides complementary voluntary risk-management guidance on resilience, transparency, oversight and accountable use. It does not establish LGIR+S criteria or certify agent accessibility; apply relevant actual obligations and local decisions separately.

### Reviewed specialist revisions

The linked specialist sources were inspected at these revisions on 28 December 2026; the section links above route to maintained repositories. Check changes since review. External documents are linked, not ingested into this corpus.

- [AAET---Agent-assisted-Accessibility-and-Experience-Testing](https://github.com/Double-FW/AAET---Agent-assisted-Accessibility-and-Experience-Testing/tree/ccb9d6111cc5303d07df8985d28264b0cccb96e9) — reviewed revision `ccb9d6111cc5303d07df8985d28264b0cccb96e9`.
- [Accessible-Chatbots](https://github.com/Double-FW/Accessible-Chatbots/tree/c6c8a8bd2784302fb92fe0473fbfb51073c1a3b3) — reviewed revision `c6c8a8bd2784302fb92fe0473fbfb51073c1a3b3`.
- [EU-AI-Act-accessibility-disability-rights-and-delivery](https://github.com/Double-FW/EU-AI-Act-accessibility-disability-rights-and-delivery/tree/519acbc8f2738d92aef7befed8339791c40b116d) — reviewed revision `519acbc8f2738d92aef7befed8339791c40b116d`.
- [Inclusive-Games-Design](https://github.com/Double-FW/Inclusive-Games-Design/tree/a9d4642ebc9e5a7a99db12406f29897a33edbaa1) — reviewed revision `a9d4642ebc9e5a7a99db12406f29897a33edbaa1`.
- [Inclusive_customer_lifecycle_mapping_and_flow](https://github.com/Double-FW/Inclusive_customer_lifecycle_mapping_and_flow/tree/30608bbd5dc3538880009b65a4111ceebedea3d0) — reviewed revision `30608bbd5dc3538880009b65a4111ceebedea3d0`.
- [LGIR-S-Agentic-Experience-Principles](https://github.com/Double-FW/LGIR-S-Agentic-Experience-Principles/tree/f439fc6f556c152e56a5c2e8d3c1dc76823f3a8f) — reviewed revision `f439fc6f556c152e56a5c2e8d3c1dc76823f3a8f`.
- [Terminology-and-Principles](https://github.com/Double-FW/Terminology-and-Principles/tree/7aab575f9d2b577ebe9d338bfee5d3fbadd193a5) — reviewed revision `7aab575f9d2b577ebe9d338bfee5d3fbadd193a5`.
- [VR_XR_and_AR_Accessibility](https://github.com/Double-FW/VR_XR_and_AR_Accessibility/tree/c56ed6a28260ff2712495a93a3e8c03c33076728) — reviewed revision `c56ed6a28260ff2712495a93a3e8c03c33076728`.

For the semantic representation, provenance, authorised reuse and machine/human pathway checks that underpin agent-mediated access, see [Structured content and machine interoperability](Multimodal_Digital_Product_and_Service_Design_Guidance.md#structured-content-and-machine-interoperability).

## Supporting evidence and source scope

[Design Thinking: people and agents](https://github.com/Double-FW/Design_Thinking/blob/main/applications/people-and-agents/experience-application.md) (draft) connects intentional experience design to the agent’s role and accountable control. The existing NIST AI RMF reference is voluntary risk-management context, not an accessibility standard or evidence that an agent is trustworthy. LGIR+S remains the Double FW candidate framework.
