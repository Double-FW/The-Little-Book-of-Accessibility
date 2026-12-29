# Stable identifiers for Double FW guidance

Status: **local repository convention; proposed reusable pattern for other Double FW repositories**. This does not rename existing identifiers, adopt a new constitutional object type, or change the constitutional framework.

## Identifier structure

Use `DFW-<collection>-<domain>-<serial>` when allocating a new family of guidance identifiers. Register a unique collection and domain prefix in the owning repository before allocation. Check the organisation's existing repositories and owning registries for collisions; uncertain availability requires review. Keep short, memorable uppercase ASCII identifiers; use serials padded to at least three digits. Neither category order, priority nor a standard number determines a serial. Retain existing domain-specific identifiers (including QA, AAET, constitutional principle and ontology IDs), aliases and source-defined identifiers. Do not retrofit them solely to make their syntax uniform.

| Local namespace | Owning register | Example |
| --- | --- | --- |
| DFW-LBA-DOC | [Knowledge Source Register](Knowledge_Source_Register.json) | DFW-LBA-DOC-014 (mobile guide) |
| DFW-LBA-MOB | [Mobile Guideline Index](Mobile_Guideline_Index.md) | [DFW-LBA-MOB-013](Knowledge%20Base%20Documents/Mobile%20First%20Accessibility%20UX%20Design%20Requirements%20and%20Testing%20Approaches.md#dfw-lba-mob-013) |
| Sxxx | [RAG Source Inventory](RAG%20Server%20Documentation/Source_Inventory.json) | S014, unchanged |

DOC IDs use the previously assigned source serials to preserve traceability. S004 remains an instruction dependency, not retrievable evidence; its DOC identity is reserved for the skill instructions. Previously unused or retired S allocations remain reserved; new document IDs take the next unallocated serial above the high-water mark. Only assign IDs to other collections after identifying an owning register and reviewing existing identifiers and rights.

## Lifecycle and references

- Keep an ID for editorial changes that preserve its meaning. Retain its stable anchor or redirect when moving/renaming files. For materially changed, split or merged guidance allocate a new ID, document the mapping and preserve the old identifier as a retired reference.
- Never reuse a retired ID. Keep a tombstone, retirement date, reason and successor reference. Do not make IDs dependent on an editorial heading slug.
- Cite the ID plus canonical URL; for evidence cite the full Git revision and exact heading or span. Resolve a moving main URL to the intended immutable revision first. A chunk ID is snapshot-local; it is not a guideline ID. A guideline ID is not a WCAG criterion, test result, decision or proof of compliance.
- Store identity, scope, source role, status and provenance separately. Preserve original originating IDs for external standards and principles. Retrieve the canonical record and required context, not the index or metadata as extra corroboration.

The pinned [constitutional MCP reference model](https://github.com/Double-FW/Terminology-and-Principles/blob/7aab575f9d2b577ebe9d338bfee5d3fbadd193a5/governance/MCP_REFERENCE_MODEL.md) uses revision-scoped URIs for validated objects. These editorial guidance IDs may be carried as source identifiers by future adapters; no new constitutional object type or running MCP endpoint is claimed.

## Adoption checklist for other repositories

1. Inventory existing namespaces, source IDs, aliases and links; preserve every published identity.
2. Select an unused repository/domain prefix for new guidance only and maintain a register with canonical paths, anchors, status and retirement mappings.
3. Add exact-ID lookup and tests for duplicates, aliases, broken anchors and retrieval, while preserving original source spans.
4. Record the pinned constitutional version and human review of migrations. Do not rewrite external standards, existing specialist IDs or historic references.
5. Propose any ecosystem-wide namespace registry or change to constitutional rules in the constitutional repository through its normal change-control process. Do not claim this local proposal is universally adopted.

