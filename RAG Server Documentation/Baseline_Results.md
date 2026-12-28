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
