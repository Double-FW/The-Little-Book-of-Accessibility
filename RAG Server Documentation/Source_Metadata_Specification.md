# Source metadata specification

Status: proposed ingestion convention; does not approve any source.

## Meaning and precedence

The original committed source is canonical. Preserve its declared YAML frontmatter as flattened declared_metadata (dotted keys). The chunker uses safe YAML parsing and fails on malformed or non-JSON-compatible metadata rather than guessing. Repository-level licensing is recorded separately. Do not infer author, language, approval or authority from a filename, commit date or publisher.

| Field | Meaning |
| --- | --- |
| title | Declared title, otherwise document heading or filename; metadata_gaps still records missing declaration |
| document_type, language | Source-declared values, otherwise unknown |
| status | First declaration of status, revision_status or review.status; status_source_key identifies which |
| approval_status | Explicit review.approval_status, otherwise unknown |
| licence | Source licence or rights declaration, otherwise unknown; licence_source_key gives provenance |
| repository_licence | Separate repository LICENSE label, not evidence that linked third-party material is licensed |
| declared_metadata | Original declared values with nested keys flattened; no promotion to policy |
| metadata_gaps | Missing declarations; unknown is not approved or rejected |

The manifest includes per-source metadata and gaps and the repository licence blob. Use this for ingestion audits; attach the exact source metadata to retrieved evidence. No unknown status is silently filled.

## Publishing new or revised sources

Where applicable declare title, document_type, language, purpose, scope, author or publisher, version, status, review.approval_status, authority, licence and related guidance. Use a YAML mapping; quote dates or values intended as text. Keep labels clear, with changes authorised by the document owner. If no verified value is available, omit the declaration or explicitly mark it unknown. Do not invent dates, owner, approval or licence. Existing source files are unchanged by this specification; metadata gaps are surfaced for the owner to resolve separately.

Editorial approval, publication, adoption by a consuming organisation, legal force and proof of implementation are distinct. Even an approved editorial document remains advisory unless independent evidence establishes a different authority. Preserve source-specific rights and qualifications. Review licences and permissions before distributing an index.

## Common schema 1.1.0

The reviewed eligibility record declares each source’s selection role and authority boundary; these are ingestion decisions, not source approval. Preserve source context, namespaced chunk IDs, exact original spans, canonical record IDs and structured pointers where present, and manifest hashes. Do not promote review-only sources into default retrieval.
