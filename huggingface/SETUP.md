# Hugging Face publication and verification

GitHub source: [Double-FW/The-Little-Book-of-Accessibility](https://github.com/Double-FW/The-Little-Book-of-Accessibility)

Destination: [GarethFW/The_Little_Book_of_Accessibility](https://huggingface.co/datasets/GarethFW/The_Little_Book_of_Accessibility)

The workflow is already in the repository at [.github/workflows/huggingface-sync.yml](../.github/workflows/huggingface-sync.yml). It runs weekly (Mondays, 07:23 UTC) or manually on the default branch. No ZIP upload, file creation, destination variable or command-line work is required for routine updates.

## Run after merging an approved update

1. Open the [repository Actions](https://github.com/Double-FW/The-Little-Book-of-Accessibility/actions).
2. Select **Update Little Book of Accessibility Hugging Face dataset**.
3. Choose **Run workflow**, keep the branch as **main**, and confirm.
4. Open the newest run. Wait for the test, export and publication steps to finish; if a step fails, inspect the failing step without revealing credentials.
5. Open the [destination files](https://huggingface.co/datasets/GarethFW/The_Little_Book_of_Accessibility/tree/main). Check the source SHA in provenance.json against the GitHub main commit used by the run, not just the presence of a green tick. Check the generated dataset card and its two configurations.

## If the token is missing or expires

Use [Hugging Face token settings](https://huggingface.co/settings/tokens) to create a fine-grained token with necessary read/write rights to this destination dataset only. Save the value as the repository secret **HF_TOKEN** at [GitHub Actions secrets](https://github.com/Double-FW/The-Little-Book-of-Accessibility/settings/secrets/actions). Do not paste token values into chat, screenshots, files, logs or variables. Keep the existing secret if it works. No HF_DATASET_ID variable is needed.

## What is published

The [explicit allowlist](export-config.json) controls files. The export is built from committed public Git objects; it does not fetch linked external resources. New or renamed source documents require a reviewed allowlist change.

- **knowledge_chunks**: selected guidance, with exact source text, parent context, permanent document IDs and (for mobile H3 guidelines) individual canonical guideline IDs and stable links. Other sources split at H1/H2.
- **documents**: complete allowlisted sources plus reference-only README, AGENTS, skill instructions, source register, manifest, identifier convention, mobile index and rights notice. These navigation and instruction records are not independent evidence and are excluded from the default knowledge chunks.
- The original extensionless essay is included with the author's permission. Jamie Knight's attributed article is included with the repository owner's confirmed redistribution permission. See [NOTICE](../NOTICE.md); original material and third-party records have distinct rights, so the dataset card reports mixed source rights.

The destination manages seven files only: README.md, LICENSE, documents.jsonl, knowledge_chunks.jsonl, provenance.json, record_schema.json and validation_report.json. Other raw files and .gitattributes are preserved. Dataset visibility is unchanged. Historical copies and downloads are not recalled by a sync.

A successful export confirms source extraction and publication safeguards, not content approval, legal compliance, operational accessibility, live RAG or model training. Actual publication is established only by a successful run and the destination's recorded source revision. If schedules are delayed or disabled, use the manual workflow.
