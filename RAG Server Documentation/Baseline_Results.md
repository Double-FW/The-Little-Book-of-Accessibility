# Little Book alignment baseline — review only

Source revision c1b46ab23da68dc00ba3401fedc9797f6d5efa5f; 18 selected documents, 631 chunks. Prior export: 20 documents, 381 chunks; v1 top-five hit 21/28 development, 4/6 challenge. The earlier questions included AGENTS and pending skill instructions. Those files are now pinned dependencies rather than indexed sources; original cases are retained in governance_review_cases.json for answer-level review, not silently treated as retrieval passes.

| Engine | Development hit / complete @5 (28) | Challenge hit / complete @5 (10) |
| --- | --- | --- |
| BM25 | 16/28 / 16/28 | 8/10 / 6/10 |
| Fielded lexical | 12/28 / 12/28 | 6/10 / 6/10 |
| Lexical fusion | 16/28 / 16/28 | 7/10 / 7/10 |

New v1 floor 16/28 and v2 floors represent the new questions and corpus; not an improvement claim or deployment threshold. No decision-producing adapter was run, so abstention and answer behaviour remain untested. All questions are synthetic and initial judgements. No tuning against challenge results. The same questions project to v1, so do not count them twice. No changes to source guidance or Hugging Face export configuration.

## Maturity-source retirement checkpoint

The owner removed the historical local maturity overview and approved routing to the [specialist AI-Ready Accessibility Maturity Model](https://github.com/Double-FW/AI-Accessibility-Maturity-Model). Source S004 is retired and must not be reused. The external model is not included in this local corpus. Its latest accessible revision and status must be checked separately. The archived governance review cases retain their historical source IDs and must not be scored against the current corpus.

Source revision `c617c751f656f210de7d2f238e0951e6e23271a4`: 17 sources, 597 chunks; 28 evidence-bearing development and 10 evidence-bearing challenge questions. The affected maturity development anchors now test the policy guide's qualification. The two affected challenge cases test correct specialist-source routing and the local corpus boundary, rather than retrieval of obsolete level names. No threshold has been lowered. Because the corpus and four questions' evidence/expectations changed, the following results are a new checkpoint, not a like-for-like improvement claim.

| Engine | Development hit / complete @5 (28) | Challenge hit / complete @5 (10) | Development MRR |
| --- | --- | --- | --- |
| BM25 | 16/28 / 16/28 | 8/10 / 8/10 | 0.467063 |
| Fielded lexical | 14/28 / 14/28 | 8/10 / 8/10 | 0.442347 |
| Lexical fusion | 16/28 / 16/28 | 9/10 / 9/10 | 0.465278 |

All original v2 development floors pass. The v1 development floor of 16 top-five chunk hits passes. No decision-producing adapter or actual answer generation was exercised. These are offline retrieval results, not evidence of live deployment or actual user experience.

## Phase 1 batch 2 checkpoint

Source revision `3805ee32114889ce5a78833a9faeb4c737bcd4ce`: 20 selected sources and 635 chunks. S021–S023 introduce draft programme management, customer experience and regulatory evidence guides. The previous development and challenge cases and floors are unchanged. The expanded corpus is different; this checkpoint does not establish a general retrieval improvement.

| Engine | Development hit / complete @5 (28) | Challenge hit / complete @5 (10) | Development MRR |
| --- | --- | --- | --- |
| BM25 | 17/28 / 17/28 | 8/10 / 8/10 | 0.442857 |
| Fielded lexical | 14/28 / 14/28 | 7/10 / 7/10 | 0.444827 |
| Lexical fusion | 17/28 / 17/28 | 8/10 / 8/10 | 0.468254 |

All existing development floors pass. Challenge results for fielded lexical and lexical fusion each fell by one hit relative to the preceding checkpoint; no challenge tuning was performed. Three additional source-discovery smoke queries are tested separately (all three pass); they do not demonstrate answer correctness or complete evidence retrieval. No decision-producing adapter, live RAG/MCP service or Hugging Face publication was exercised.

## Phase 1 batch 3 checkpoint

Source revision `d7a95ffbbae31b3b8a39a856b8843ff6510f31b3`: 23 selected sources and 671 chunks. S024–S026 introduce draft technical assurance, inclusive research and ethical measurement guides. Previous development and challenge cases and floors are unchanged. The corpus has expanded; this checkpoint does not establish a general retrieval improvement.

| Engine | Development hit / complete @5 (28) | Challenge hit / complete @5 (10) | Development MRR |
| --- | --- | --- | --- |
| BM25 | 17/28 / 17/28 | 8/10 / 8/10 | 0.460714 |
| Fielded lexical | 14/28 / 14/28 | 6/10 / 6/10 | 0.442744 |
| Lexical fusion | 17/28 / 17/28 | 8/10 / 8/10 | 0.488690 |

All existing development floors pass. Fielded lexical challenge top-five hits declined by one from batch 2; BM25 challenge top-ten evidence hits also fell from 10/10 to 9/10. No challenge tuning or threshold change. Six source-discovery smoke queries pass (including the three new sources); they do not establish complete evidence retrieval or answer quality. No decision-producing adapter, live deployment or Hugging Face publication was exercised.

## Phase 1 batch 4 checkpoint

Source revision `dd86116b77725fd351b141dfa079c105f95f3b40`: 26 selected sources and 707 chunks. S027–S029 introduce draft brand experience, AI-mediated accessibility and cultural participation guidance. Previous evidence-bearing development/challenge cases and floors are unchanged.

| Engine | Development hit / complete @5 (28) | Challenge hit / complete @5 (10) | Development MRR |
| --- | --- | --- | --- |
| BM25 | 17/28 / 17/28 | 8/10 / 8/10 | 0.442857 |
| Fielded lexical | 14/28 / 14/28 | 8/10 / 8/10 | 0.442460 |
| Lexical fusion | 17/28 / 17/28 | 8/10 / 8/10 | 0.483333 |

All previous development floors pass. Fielded lexical challenge hit@5 recovers from 6/10 to 8/10; BM25 and fusion challenge top-five counts are unchanged. BM25 development and challenge reciprocal rank decrease slightly; BM25 challenge top-ten evidence remains 9/10. No tuning against challenge results or threshold change. Nine source-discovery queries pass, including the three new guides. These are offline retrieval results, not proof of improved general retrieval, complete evidence, answer quality or a live deployment. No decision-producing adapter or HF publication was exercised.

## Phase 1 batch 5 checkpoint

Source revision `e744ed67e7980933038b8988244c881799b506c8`: 27 selected sources and 731 chunks. S030 introduces draft corporate communications guidance; S008 and S015 retain their IDs with language/otherness and structured-content/interoperability extensions. The existing development/challenge cases and floors are unchanged.

| Engine | Development hit / complete @5 (28) | Challenge hit / complete @5 (10) | Development MRR |
| --- | --- | --- | --- |
| BM25 | 17/28 / 17/28 | 8/10 / 8/10 | 0.442857 |
| Fielded lexical | 15/28 / 15/28 | 7/10 / 7/10 | 0.423313 |
| Lexical fusion | 17/28 / 17/28 | 8/10 / 8/10 | 0.441667 |

All prior development floors pass, with 12 source-discovery queries passing, including checks for the two exact extended heading paths. Fielded lexical development hit@5 increases by one; its challenge hit@5 decreases by one. Fielded and fusion reciprocal ranks decline; BM25 challenge top-ten evidence remains 9/10. Documented without tuning against challenge or changing thresholds. Offline retrieval is not answer quality or a live deployment. No decision-producing adapter or Hugging Face publication was exercised.

## Phase 1 corporate analysis and reporting checkpoint

Source revision `b1ab024e50f09be9066f2794ff31ee4832d58bf4`: 28 selected sources and 760 chunks. S031 introduces draft strategic management guidance for SWOT, Balanced Scorecard, 7S, Ansoff and GE–McKinsey Nine-Box. Existing development evidence anchors are preserved; Q03's two development cases now also recognise explicitly qualifying 7S evidence in S031. Before recognising that alternative, BM25 MRR was 0.398214 (below the existing 0.413492 floor) because the new guide ranked above the original evidence for both questions. Original development benchmark and holdback still return 17/28 and 8/10 evidence hits at five, respectively. Challenge questions, labels and all floors are unchanged; no challenge tuning.

| Engine | Development hit / complete @5 (28) | Challenge hit / complete @5 (10) | Development MRR |
| --- | --- | --- | --- |
| BM25 | 17/28 / 17/28 | 8/10 / 8/10 | 0.442857 |
| Fielded lexical | 15/28 / 15/28 | 8/10 / 8/10 | 0.443750 |
| Lexical fusion | 17/28 / 17/28 | 8/10 / 8/10 | 0.479167 |

All development floors pass with the expanded evidence labels. Scores are not strictly comparable to the previous v2 development checkpoint because of that label change; no general retrieval improvement is established. BM25 challenge top-ten evidence remains 9/10. Fifteen source-discovery queries pass, including three for the new guide. RAG freshness, inventory, chunks and routing checks, 23 RAG unit tests, 16 export/publishing unit tests (with mocked publishing), and relative link/anchor checks on changed source documents passed. No live RAG/MCP, decision-producing adapter or Hugging Face publication was exercised.

## Phase 2 internal consistency checkpoint

Source revision `31cdf24ae3f0ef28c24c9e5821a7b085982d5618`: 28 selected sources and 760 chunks (same source IDs). See the [editorial consistency review](../Editorial_Consistency_Review.md) for the proposed content changes, remaining owner decision and phase gates. The maintenance record is excluded from the retrievable evidence corpus. Development and challenge test cases, evidence labels and existing floors are unchanged from the corporate analysis checkpoint.

| Engine | Development hit / complete @5 (28) | Challenge hit / complete @5 (10) | Development MRR |
| --- | --- | --- | --- |
| BM25 | 16/28 / 16/28 | 8/10 / 8/10 | 0.422321 |
| Fielded lexical | 15/28 / 15/28 | 8/10 / 8/10 | 0.436990 |
| Lexical fusion | 17/28 / 17/28 | 8/10 / 8/10 | 0.477679 |

All existing development floors pass, with BM25 development hit@5 down by one and all three development reciprocal ranks slightly lower. The original development benchmark also drops from 17/28 to 16/28. Challenge top-five hits are unchanged; BM25 challenge top-ten hits remain 9/10. No challenge tuning, evidence-label change or threshold reduction. These are limited offline retrieval checks, not proof of answer quality or general retrieval improvement. All 15 source-discovery queries, RAG freshness/inventory/chunk checks, 23 RAG unit tests and 17 root unit tests (16 export/publishing tests with mocked publication plus the new relative-link/anchor regression test) passed. No live deployment or Hugging Face publication.

## Phase 3 supporting evidence checkpoint

Source revision `d2704e20bec23468560fa1c4a7e04ef8172eae2e`: 28 selected sources and 786 chunks (same source IDs). All 26 knowledge-base documents have an explicit source-scope or editorial note. The [evidence review](../Evidence_Review.md) records 43 Double FW repositories, 291 distinct per-document repository URLs, 26 historical revision combinations, 53 external URLs attempted and 13 differences/limitations for inspection. It is excluded from retrievable guidance and the HF allowlist. Direct external source access was limited for 15 URLs; the review is not a full-text or legal audit.

| Engine | Development hit / complete @5 (28) | Challenge hit / complete @5 (10) | Development MRR |
| --- | --- | --- | --- |
| BM25 | 16/28 / 16/28 | 8/10 / 8/10 | 0.416369 |
| Fielded lexical | 15/28 / 15/28 | 8/10 / 8/10 | 0.435502 |
| Lexical fusion | 17/28 / 17/28 | 8/10 / 8/10 | 0.458036 |

All existing floors pass, unchanged questions and labels. Development and challenge top-five hit counts are unchanged from Phase 2; reciprocal ranks vary (development MRR slightly lower for all three). BM25 challenge top-ten hits remain 9/10. No thresholds reduced, no challenge tuning, no general retrieval improvement claimed. RAG freshness, integrity and all 23 RAG unit tests, 15 source-discovery queries and 17 root unit tests (including relative-link checks and simulated Hugging Face publishing) passed. No live RAG/MCP or HF publication was exercised.

## Phase 4 mobile guidance checkpoint

Source revision `006e4b3b32e6e8bd28bff46543209370047a802e`: 28 selected sources, 804 chunks. S014 retains its ID and existing headings, adds evidence routes to all 49 guidelines (33 existing, 10 additional mobile/platform, six agentic). The QA source revision inspected was `26ef770bceb2d4058601400051f806972293f000`, AAET `ccb9d6111cc5303d07df8985d28264b0cccb96e9`, LGIR+S `f439fc6f556c152e56a5c2e8d3c1dc76823f3a8f`. BBC direct access was blocked; no BBC-specific verification claimed. Canonical QA requirements, web procedures and AAET fixture checks are distinguished from native-device and participant evidence.

| Engine | Development hit / complete @5 (28) | Challenge hit / complete @5 (10) | Development MRR |
| --- | --- | --- | --- |
| BM25 | 17/28 / 17/28 | 8/10 / 8/10 | 0.433135 |
| Fielded lexical | 15/28 / 15/28 | 8/10 / 8/10 | 0.445918 |
| Lexical fusion | 17/28 / 17/28 | 8/10 / 8/10 | 0.492560 |

All existing floors pass; questions, evidence labels and challenge remain unchanged. Original benchmark increases from 16/28 to 17/28 at five; challenge top-five remains 8/10 and BM25 top-ten 9/10. Freshness, inventory, chunk and routing checks and 23 RAG unit tests pass. No live RAG/MCP, native app assessment, participant evaluation or Hugging Face publication exercised.

## Phase 4 addendum: mobile guideline identification and navigation

Source revision `f31894f42d669bb4b55ae7c77f85ab422c7aab57`: 28 selected sources and 805 chunks. S014 retains all 49 original guideline headings, requirement text and evidence links, with permanent IDs DFW-LBA-MOB-001 through DFW-LBA-MOB-049, explicit link anchors and improved layout. The Mobile Guideline Index is a pinned navigation dependency, not independent retrievable evidence. The chunker associates every guideline part with its canonical ID and exact-ID retrieval; 49/49 ID-only fielded retrieval queries return the correct guideline first. No existing benchmark questions, labels or floors were changed.

| Engine | Development hit / complete @5 (28) | Challenge hit / complete @5 (10) | Development MRR |
| --- | --- | --- | --- |
| BM25 | 17/28 / 17/28 | 8/10 / 8/10 | 0.430159 |
| Fielded lexical | 15/28 / 15/28 | 8/10 / 8/10 | 0.457823 |
| Lexical fusion | 17/28 / 17/28 | 9/10 / 9/10 | 0.486607 |

All existing floors pass. Original top-five benchmark remains 17/28 and holdback remains 8/10; BM25 challenge top-ten stays 9/10. Fusion challenge top-five increases by one without challenge tuning; these are limited offline results. Freshness, inventory, chunk and routing checks, 24 RAG unit tests, 19 root unit tests (including the new ID/index and layout checks), and local GFM rendering structure checks passed. No live RAG/MCP or Hugging Face publication was exercised.

## Phase 5 repository integration checkpoint

Source revision `d6cda2e0601c40a52fa9b0f6aaf1d52d89dd372e`: 28 selected RAG sources, 806 chunks; all existing S and mobile guideline IDs remain. Added 29 permanent document identities including the non-evidence skill instructions, canonical URLs, explicit source rights/review metadata, pinned constitutional manifest and source register as navigation dependencies. The user confirmed the attributed article's RAG/Hugging Face redistribution and the original extensionless essay's Hugging Face distribution; no broader licence inferred. See [Phase 5 review](../Phase_5_Integration_Review.md).

| Engine | Development hit / complete @5 (28) | Challenge hit / complete @5 (10) | Development MRR |
| --- | --- | --- | --- |
| BM25 | 17/28 / 17/28 | 8/10 / 8/10 | 0.430159 |
| Fielded lexical | 15/28 / 15/28 | 8/10 / 8/10 | 0.457823 |
| Lexical fusion | 17/28 / 17/28 | 9/10 / 9/10 | 0.486607 |

All prior floors, questions and evidence labels are unchanged; no challenge tuning. Original benchmark 17/28 top-five, holdback 8/10 top-five, 9/10 top-ten. RAG integrity/freshness, 24 RAG tests (49/49 exact mobile IDs first), 22 root tests, pinned manifest schema and metadata-only constitutional validator passed. Local HF 1.1.0 export verified 37 source files including licence, 36 complete document records and 555 knowledge sections from 28 distinct content sources; exactly 49 mobile guideline sections, reference assets separated, both original source texts preserved. Local export only, not publication. The public HF card showed the pre-Phase-4 source revision 25f346223dd3a5061cc349b807a430f849fc5eea before these changes; verify after merge and workflow execution. No live RAG/MCP deployment or full constitutional object-bundle validation.
