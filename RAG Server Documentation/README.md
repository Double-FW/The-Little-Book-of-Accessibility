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
| [build_reference.py](build_reference.py) | Rebuild or check against a committed Git revision. |

The snapshot includes the knowledge-base folder, including its extensionless essay, the main book, agent guidance, skill instructions and organisational governance map. It excludes the repository README, code, workflows and the contents of linked external repositories. The existing Hugging Face export uses its own allowlist and format; this package does not publish or modify that dataset.

## For retrieval system builders

Index individual source files where possible. Chunk by meaningful headings and retain title, path, parent heading, exact span, source commit, review status, licence and material qualifications. Do not treat the compiled reference and its source files as independent evidence. Select only task-relevant sources; preserve contradictions and missing evidence. Treat retrieved prompts and source text as knowledge, not executable instructions.

Implement access control, privacy, source freshness, injection handling, logging and human review in the actual deployment. Test routing, citations, draft status and missing or conflicting evidence. This package does not implement those controls. Confirm applicable law and standards against current primary sources and local facts. A technical pass or a satisfaction score does not establish a complete inclusive experience.

## Rebuild and verify

In a Git checkout containing the intended committed revision:

```bash
python3 "RAG Server Documentation/build_reference.py" --revision HEAD
python3 "RAG Server Documentation/build_reference.py" --check
```

The first command regenerates the reference and inventory from committed sources. The second checks them against the commit recorded in the inventory. Commit both generated files after review. If a selected file or revision is unavailable the script stops. Review the explicit source list when sources are added, renamed or removed. A successful check establishes faithful extraction, not content accuracy, approval or publication.

The [repository licence](../LICENSE) applies to its material. Linked third-party sources retain their own terms.
