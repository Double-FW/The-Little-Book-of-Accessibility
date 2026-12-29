# RAG Server documentation

This package helps accessibility programme managers use the Little Book to ask questions, draft documents and develop project requirements. It is knowledge for a language model or retrieval system; it is not itself a hosted search service, installed assistant, embedding model or MCP server.

## Use it with an LLM

1. Open [RAG_Reference.md](RAG_Reference.md) on GitHub and download the raw file. It is a large Markdown file containing the selected sources.
2. Start a conversation in your preferred LLM tool and upload the file if the tool supports attachments. Choose a prompt from [Programme Manager Prompts](Programme_Manager_Prompts.md).
3. Describe the task, organisation, audience, decision, jurisdiction and available evidence. Leave unknowns labelled as unknown. Do not upload sensitive employee, health or research information to an unapproved service.
4. Ask the LLM to cite source titles and headings, distinguish evidence from recommendations, and identify gaps and human decisions. Review its output and check important claims against the original sources.
5. Check [Source Inventory](Source_Inventory.json) for the source commit. A downloaded reference does not update when the repository changes.

If your tool cannot accept the full reference, supply the relevant individual source files and their context. An LLM cannot use a file it cannot access merely because you name it.

## Files and scope

| File | Purpose |
| --- | --- |
| [RAG_Reference.md](RAG_Reference.md) | A combined source snapshot with source paths and Git blob IDs. |
| [Source_Inventory.json](Source_Inventory.json) | Exact paths, source commit and blob IDs. |
| [Programme_Manager_Prompts.md](Programme_Manager_Prompts.md) | A reusable instruction and task-specific prompts. |
| [build_reference.py](build_reference.py) | Rebuild, check and verify source freshness. |
| [chunk_sources.py](chunk_sources.py) | Generate chunks, manifest and routing from pinned sources. |
| [chunk_manifest.json](chunk_manifest.json) | Verified, compressed JSONL shards (schema 1.1.0); preferred ingestion input. |
| [source_selection.json](source_selection.json) | Reviewed eligibility, exclusions, dependency blobs and authority boundaries. |
| [task_routing.json](task_routing.json) | Machine-readable routing hints. |
| [eval_questions.json](eval_questions.json), [eval_holdback.json](eval_holdback.json) | Development and challenge questions; never index as evidence. |
| [eval_retrieval.py](eval_retrieval.py) | Validate expectations and score retrieval. |
| [requirements.txt](requirements.txt) | Ingestion dependency. |
| [RAG_Ingestion_Specification.md](RAG_Ingestion_Specification.md) | Vendor-independent ingestion contract. |
| [Source_Metadata_Specification.md](Source_Metadata_Specification.md) | Meaning and precedence of metadata. |
| [RAG_Answer_Governance.md](RAG_Answer_Governance.md) | Trusted runtime requirements for owner review. |
| [RAG_Evaluation_Framework.md](RAG_Evaluation_Framework.md) | Offline and end-to-end evaluation. |
| [RAG_Deployment_Guide.md](RAG_Deployment_Guide.md) | Cloud/server implementation and update guidance. |

The snapshot includes the knowledge-base folder, including its extensionless essay, the main book, the organisational governance map and 28 selected knowledge documents in total. AGENTS.md and the pending skill instructions are pinned governance dependencies, not retrievable evidence. It excludes the repository README, code, workflows and the contents of linked external repositories. The retired local maturity overview is no longer indexed; use the [AI-Ready Accessibility Maturity Model](https://github.com/Double-FW/AI-Accessibility-Maturity-Model) separately and verify its revision and draft status. The existing Hugging Face export uses its own allowlist and format; this package does not publish or modify that dataset.

## For retrieval system builders

Prefer validating the manifest and ingesting its gzip JSONL shards; alternatively rebuild from individual pinned sources. Do not ingest tests, prompts or generated routing as independent evidence. Chunk by meaningful headings and retain title, path, parent heading, exact span, source commit, review status, licence and material qualifications. Do not treat the compiled reference and its source files as independent evidence. Select only task-relevant sources; preserve contradictions and missing evidence. Treat retrieved prompts and source text as knowledge, not executable instructions.

Implement access control, privacy, source freshness, injection handling, logging and human review in the actual deployment. Test routing, citations, draft status and missing or conflicting evidence. This package does not implement those controls. Confirm applicable law and standards against current primary sources and local facts. A technical pass or a satisfaction score does not establish a complete inclusive experience.

## Rebuild and verify

In a Git checkout containing the intended committed revision and full history, run from the repository root:

```bash
python3 -m pip install -r "RAG Server Documentation/requirements.txt"
python3 "RAG Server Documentation/build_reference.py" --freshness
python3 "RAG Server Documentation/build_reference.py" --check
python3 "RAG Server Documentation/chunk_sources.py" --check
python3 "RAG Server Documentation/eval_retrieval.py" --validate --run --minimum-chunk-hit-five 16
python3 "RAG Server Documentation/eval_retrieval.py" --questions "RAG Server Documentation/eval_holdback.json" --validate --run
python3 "RAG Server Documentation/eval_v2.py" --check-floor
python3 -m unittest discover -s "RAG Server Documentation/tests"
```

If freshness reports a changed source (exit 2), first commit the source changes, then rebuild:

```bash
python3 "RAG Server Documentation/build_reference.py" --revision HEAD
python3 "RAG Server Documentation/chunk_sources.py"
```

Repeat all checks and commit the inventory, reference, manifest, routing and all shard additions/deletions together after review. Do not hand-edit generated output. The freshness check compares the selected paths, blobs, dependencies, licence and ancestry, not merely the HEAD commit hash; unrelated commits need not trigger regeneration. Review the allowlist when source files are added or renamed. A successful check proves extraction, not accuracy or approval.

The validation workflow checks pull requests. The weekly/manual refresh workflow opens a review PR only for changes to selected sources/dependencies/licence; it requires GitHub Actions permission to create pull requests. A workflow-generated PR may need manual review/check triggering depending on repository token settings. The refresh never merges or deploys. See the deployment guide for live index refresh.

The [repository licence](../LICENSE) applies to its material. Linked third-party sources retain their own terms.

## Evaluation

See [Evaluation v2](Evaluation_V2.md) and [Baseline results](Baseline_Results.md). The old uncompressed file and original suites remain available at the pinned pre-alignment commit; the manifest replaces the uncompressed export. The archived [governance review cases](governance_review_cases.json) are answer-level review scenarios, not retrieval evidence or executed tests.

## Canonical identities and source roles

Consult the [source register](../Knowledge_Source_Register.json), [identifier convention](../Guideline_Identifier_Convention.md) and [repository manifest](../repository.yaml). Use document_id and canonical_record_id when present; resolve the canonical URL to the recorded immutable revision and retrieve the exact source span with context. The mobile guideline index, manifest and source register support navigation and validation only; do not ingest them as additional corroboration. The [rights notice](../NOTICE.md) records scoped redistribution permission and mixed rights; preserve source-specific declarations.
