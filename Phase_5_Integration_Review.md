# Phase 5 — Repository integration and publication review

Status: proposed repository update, pending merge. This maintenance record is excluded from the RAG evidence corpus and Hugging Face export. It does not approve underlying content, confirm legal claims or establish deployed services.

## Baseline and decisions

Baseline: merged Phase 4 and identifier addendum at GitHub commit 0e56f07. Preserve all original titles, source paths, existing S IDs and mobile guideline IDs. The historical Phase 2 and Phase 3 records remain unchanged. The Phase 4 mobile review could not retrieve BBC guidance; that remains an open evidence gap. No additional policy, legal, conformance or participant evaluation is performed here.

| Scope | Decision |
| --- | --- |
| Metadata | 28 RAG content sources and the skill instruction dependency receive permanent document IDs, canonical URLs and maintenance metadata; original review, author, licence and historical revision assertions remain. Legacy unknowns are explicit, not a new content approval. |
| ID namespaces | DFW-LBA-DOC and DFW-LBA-MOB are local reserved families; no other repository IDs are migrated. Reuse pattern is proposed; see [Identifier Convention](Guideline_Identifier_Convention.md). |
| Canonical references | 114 distinct specialist main-branch paths checked against available local snapshots, none missing; no claim of live verification of every external link or fragment. Preserve historical pinned citations and originating authority. |
| Rights | Owner confirmed permission on 29 December 2026 to redistribute Jamie Knight's attributed article in both RAG and Hugging Face, and confirmed authorship and Hugging Face permission for the extensionless essay. Preserve attribution and limited scope. See [NOTICE](NOTICE.md). |
| Hugging Face | Public dataset card checked on 29 December 2026: recorded source revision 25f346223dd3a5061cc349b807a430f849fc5eea, before Phase 4. New export uses version 1.1.0 with stable mobile guideline sections and mixed rights; publication follows merge via existing workflow. |
| Human navigation | README task links, topic map, source register, ID convention, mobile index, change history, current setup guide and ownership/rights notes. |
| AI navigation | AGENTS, skill instructions, historic governance map addendum, canonical identity metadata, task routing, chunk ownership and exact ID resolution. Instructions/reference records are retained in the HF documents view only, not default knowledge. |

## Constitutional alignment

Manifest pinned to [Terminology-and-Principles at 7aab575f9d2b577ebe9d338bfee5d3fbadd193a5](https://github.com/Double-FW/Terminology-and-Principles/tree/7aab575f9d2b577ebe9d338bfee5d3fbadd193a5), ontology 3.0.0 and principle registry 1.0.0. The repository schema is copied from that exact revision for local validation. The registry remains in review; these references are scope mappings, not claims of formal object-bundle validation or approval.

| Constitutional principle IDs (pinned registry) | Relevant local guidance |
| --- | --- |
| P-001, P-101, P-102, P-103, P-105 | [Principles](Knowledge%20Base%20Documents/Principles.md), [Inclusive Research](Knowledge%20Base%20Documents/Inclusive%20Research%20Participation%20and%20Co-design.md), [Mobile guide](Knowledge%20Base%20Documents/Mobile%20First%20Accessibility%20UX%20Design%20Requirements%20and%20Testing%20Approaches.md) |
| P-002, P-003, P-004, P-201–P-205 | [Assurance](Knowledge%20Base%20Documents/Accessibility%20Testing%2C%20Evaluation%20and%20Assurance.md), [Data and evidence](Knowledge%20Base%20Documents/Disability%20Data%20Measurement%20and%20Evidence.md), [Regulatory guidance](Knowledge%20Base%20Documents/Understanding%20Accessibility%20Regulation%20Compliance%20and%20Evidence.md) |
| P-005, P-104, P-305 | [Programme](Knowledge%20Base%20Documents/Managing%20an%20Accessibility%20and%20Inclusion%20Programme.md), [Corporate reporting](Knowledge%20Base%20Documents/Corporate%20Analysis%20and%20Reporting%20Models%20for%20Accessibility%20and%20Inclusion.md) |
| P-301–P-304 | [AI-mediated experiences](Knowledge%20Base%20Documents/AI-mediated%20Accessibility%20and%20Agentic%20Experiences.md), [AGENTS](AGENTS.md) and [Answer governance](RAG%20Server%20Documentation/RAG_Answer_Governance.md) |

A claim, evidence, assessment, finding, recommendation, decision and measured outcome are distinct. Maintain applicable law/standard/policy authority and source context; do not promote advisory guidance or technical results to organisational decisions or conformance. The Little Book is a prose guidance collection with identity and provenance packaging, not a validated constitutional knowledge-object graph. A deployed MCP adapter would need revision-scoped resource types, access checks and object-bundle validation as applicable.

## Release checks

See the [RAG baseline](RAG%20Server%20Documentation/Baseline_Results.md) for reproducible integrity and retrieval scores. Local export must reproduce exact source bytes; mobile guideline records carry canonical IDs per section; data view versus reference-only boundaries and publishing guardrails are tested. The manifest is checked against the pinned local schema. Live publication, model training and server deployment are not established by these tests.

After merge, run the [existing Hugging Face workflow](huggingface/SETUP.md) and verify the actual destination source SHA. Do not claim publication from a proposed PR or local export.

