# RAG ingestion specification

Status: implementation guidance for owner review; not deployed policy.

## Corpus and provenance

Use the reviewed allowlist in source_selection.json and the pinned Source_Inventory.json. A server may ingest the verified schema 1.1.0 gzip JSONL shards listed in chunk_manifest.json, or rebuild from committed Git sources. Do not also index the compiled reference, prompt collection, evaluation questions, tests or generated routing table as independent knowledge. Linked external repositories are not part of this corpus. Verify compressed and decoded SHA-256 and counts before indexing. AGENTS.md, the pending skill instructions and the Hugging Face export configuration are pinned dependencies, not evidence. Respect selection_role, authority and default_retrieval: the package is review-only and must be explicitly selected.

Verify the inventory and generated files before importing. Keep an index generation identifier comprising the source revision, chunker version, chunk parameters and the hashes of imported files. Keep the embedding model/version, index configuration and ingestion timestamp alongside it. Build a new index and switch to it atomically after validation; remove obsolete records, never mix generations silently, and retain a rollback pointer.

## Records

Each JSONL line is a chunk. Keep globally namespaced chunk_id within its index generation; it is not a permanent cross-revision ID. Keep source_id, source_repository, source_path, source_blob, source_revision, title, heading_path, also_covers, part, line_start and line_end. Use search_text for text retrieval and text for evidence. Preserve the metadata defined in [the metadata specification](Source_Metadata_Specification.md). All line spans are one-based and inclusive. Cite the original source at its recorded revision, e.g. the GitHub blob URL with URL-encoded path and #Lstart-Lend. Verify the cited passage supports the claim.

Use heading_path and also_covers to identify broader context. Retrieve neighbouring parts and parent headings when a passage needs qualification, definitions, table headers, examples or evidence limits. A chunk is not an independent assertion. Character targets are soft; check tokenizer limits before indexing. Tables or fenced blocks may exceed the target; if the embedding service cannot accept them, split at rows or meaningful boundaries, repeat headers in derived search text, preserve original spans and link all parts to the original chunk. Do not silently truncate.

## Retrieval

Route by task using task_routing.json as a hint, not a hard filter; multiple tasks and incidental relevant sources may need consideration. Combine lexical search (exact titles, IDs and terminology) with semantic retrieval, then rerank for relevance and qualifications. Tune on development questions, not the hold-back set. A practical starting point is to retrieve 20 candidates and rerank to 5–10 evidence groups, expanding surrounding context where necessary. These are starting settings, not guaranteed thresholds.

Include declared metadata as separately queryable fields; attach metadata even when text is retrieved without it. Distinguish unknown metadata from missing knowledge. Detect duplicates by provenance rather than counting copies of the same claim as independent support. If relevant sources disagree, expose both with their status. Do not guess a source's status, content or external law.

Apply [answer governance](RAG_Answer_Governance.md) independently of search ranking. If evidence is insufficient, state the gap, ask for missing facts where useful and avoid a definitive unsupported answer. Validate the final system using the [evaluation framework](RAG_Evaluation_Framework.md).

## Canonical identities and source roles

Consult the [source register](../Knowledge_Source_Register.json), [identifier convention](../Guideline_Identifier_Convention.md) and [repository manifest](../repository.yaml). Use document_id and canonical_record_id when present; resolve the canonical URL to the recorded immutable revision and retrieve the exact source span with context. The mobile guideline index, manifest and source register support navigation and validation only; do not ingest them as additional corroboration. The [rights notice](../NOTICE.md) records scoped redistribution permission and mixed rights; preserve source-specific declarations.
