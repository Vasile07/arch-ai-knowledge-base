# Architecture: arch-ai-knowledge-base

Status legend: **Decided** (confirmed by the author), **Proposed** (suggested, not confirmed), **Open** (needs a decision). Do not treat Proposed or Open items as facts.

## 1. Purpose

This repository is the source of the knowledge that ArchAI's retrieval step (RAG) draws on. It contains Markdown documents only: no code, no build, and no deployment. Its structure matters because other components depend on it: the retrieval index is built from it, and the evaluation refers to its documents by path.

## 2. Context

```mermaid
flowchart LR
  KB["arch-ai-knowledge-base<br/>Markdown documents"] -->|"pinned commit"| ING["arch-ai-model<br/>ingestion: chunk and embed"]
  ING --> IDX[("vector index<br/>build artifact, not committed")]
  IDX --> RET["retrieval in the model server"]
  RET --> GEN["prompt and language model"]
```

- The knowledge base is the only source of retrieved content.
- `arch-ai-model` owns retrieval end to end (workspace ADR-0001): it reads this repository at a **pinned commit** and builds the vector index from it. The index is a build artifact and is never committed here.
- Every evaluation run records the knowledge base commit it used, so results can be tied to an exact version of the knowledge.
- The ingestion pipeline is not implemented yet. Everything about how the documents are consumed is design intent until it is.

## 3. Content

25 documents in 5 categories, 27,619 words in total at the time of writing. Documents have between 880 and 1,379 words (median 1,117) and between 13 and 17 `##` sections. The longest single section has 322 words.

| Category | Documents | Purpose |
|---|---|---|
| Architecture Patterns | 5 | Patterns with advantages, disadvantages, when to use or avoid them, and SaaS considerations |
| SaaS Concepts | 6 | Concepts specific to SaaS: multi-tenancy, isolation, authentication, authorization, billing, API gateway |
| Technologies | 5 | Concise references for technologies common in cloud-native systems |
| Quality Attributes | 5 | Quality attributes and the trade-offs between them |
| ADR Templates | 4 | Reusable decision records for common decisions (database, authentication, deployment, caching) |

The exact list of files is in the [README](README.md).

### Document structure

All documents in a category use the same sequence of `##` headings. The required headings per category are defined in [CODING_STYLE.md](CODING_STYLE.md) and checked by CI. Current facts that retrieval can rely on:

- Documents are plain Markdown with `#` for the title and `##` and `###` for sections.
- There is no front matter, no images, and no hyperlinks between documents. Cross references ("Related Patterns", "Related Concepts") name things as plain text.
- The documents contain tables and a few code blocks.

## 4. How the documents are meant to be consumed

| Aspect | State |
|---|---|
| Index built from a pinned commit of this repository | Decided |
| Index not committed to this repository | Decided |
| Chunking by heading (`##` sections, split further where long), keeping the document title and section heading with each chunk | Proposed; chunk size and overlap are decided in `arch-ai-model` |
| Tagging a commit when an evaluation run starts (for example `eval-v1`) | Decided |
| Front matter with a stable document ID, category, and tags | Open |
| Hyperlinks between related documents | Open |

## 5. Stable paths

The evaluation scenarios list the documents that are relevant to them (`relevant_kb_docs`) **by file path**, and retrieval metrics are computed from those labels. For that reason:

- Files and folders are not renamed or moved without a good reason. This is why the existing mixed file naming styles were kept.
- If a document must move, the change is a deliberate pull request that also updates every scenario that references it.
- New documents follow the convention in [CODING_STYLE.md](CODING_STYLE.md).

## 6. Rules once the evaluation has started

The evaluation protocol (`arch-ai-model/eval/README.md`) depends on the knowledge base staying controlled:

- **Coverage groups.** Scenarios are labeled `covered`, `partial`, or `uncovered` relative to this knowledge base. Adding a document about a topic that an `uncovered` scenario relies on changes that scenario's group. After scenarios are labeled, check the scenarios before adding or removing documents.
- **No edits during scored runs.** Do not change documents between the first and last run of a scored evaluation. Pin a commit, and record it.
- **Independence from reference answers.** The reference answers of the scenarios come from independent sources. Do not copy reference text into the knowledge base, and do not write documents from a scenario's reference. If a document overlaps a scenario's reference, record it in that scenario's `kb_overlap`.

## 7. Quality checks and changes

- Changes are made through pull requests to `main`.
- CI checks: Markdown lint, the required `##` sections of each category, and relative links in the repository-level documents.
- Retrieval quality is not checked here. It is measured in `arch-ai-model` by the retrieval metrics of the evaluation.
- This repository is public. Content must be original writing, with no secrets and no copied text from copyrighted sources.

## 8. Open decisions

- **Provenance of the content.** Which sources the documents draw on, and how they were written, is not recorded. The dissertation will need this. Options: a "References" section in every document, or a single sources file.
- **Scope list.** An explicit list of topics that are in and out of scope, so that `uncovered` scenarios can be chosen deliberately.
- **Front matter and stable IDs** (see section 4).
- **Chunking parameters** (decided in `arch-ai-model`).

When one of these is decided, update this file in the same pull request, and write an ADR if the decision is significant.