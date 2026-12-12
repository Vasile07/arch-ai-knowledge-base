# Coding style: arch-ai-knowledge-base

This repository contains documents, not code. "Coding style" here means how documents are structured and written. Tools check the mechanics (Markdown lint and a structure check in CI). This file defines the structure those tools check, and covers what they cannot. If CI and this file disagree, CI wins and this file should be fixed.

Conventions marked **Proposed** are suggestions that are not confirmed yet. Everything else describes what the existing documents already do.

## 1. Principles

Every document in a category folder should:

- focus on a single topic
- be concise and factual, in English
- avoid marketing language
- emphasize architectural reasoning, not feature lists
- explain advantages and disadvantages, and describe trade-offs where they apply
- include SaaS-specific considerations
- stay vendor-neutral where possible: name products as examples, never as recommendations
- be original writing. Do not copy text from books, articles, or documentation

The knowledge base targets early-stage architecture design for cloud-native SaaS applications. Topics outside that scope are left out on purpose (see the [README](README.md)).

## 2. Where documents live and how they are named

- Every document lives directly inside one of the five category folders: `Architecture Patterns`, `SaaS Concepts`, `Technologies`, `Quality Attributes`, `ADR Templates`. No nested folders.
- **Do not create a new category** without discussing it. A new category needs changes to the README, to `ARCHITECTURE.md`, and to the CI structure check.
- Existing file and folder names are **not changed**. Other parts of ArchAI refer to documents by path (see `ARCHITECTURE.md`, section 5).
- File names of new documents (**Proposed**): the words of the title, each capitalized, joined by hyphens, with no spaces, for example `Rate-Limiting.md`. Acronyms stay in upper case (`API-Gateway.md`). The existing names mix this style with others (`LayeredArchitecture.md`, `Tenant-isolation.md`), and that is accepted.
- File names end with `.md` and contain no spaces.

## 3. Structure of a document

- One `#` title that names the topic exactly as a reader would, for example `# Layered Architecture`. In ADR Templates the title is `# ADR Template: <Topic>`, and the template itself starts with a second heading, `# ADR: <Topic>`. This is the only place where a second `#` heading is allowed.
- Sections are `##` headings. Subsections use `###` and `####`. Do not skip levels.
- **Required sections.** Every document has all required `##` sections of its category, with the exact heading text (case-sensitive), **in the order listed**. Documents may add topic-specific sections (for example `Isolation Levels`, `Event Types`) anywhere between the required ones. Do not rename or reorder required sections.
- `Summary` is the last `##` section of every document.
- Sections are separated by a horizontal rule (`---`), except the first `##` section right after the title (and `## Status` right after `# ADR: <Topic>`).
- "Related ..." sections list related items by name as plain text. The documents do not link to each other (**Open**, see `ARCHITECTURE.md`).

### Required sections per category

**Architecture Patterns** (14)

1. Overview
2. Core Principles
3. Architecture
4. Advantages
5. Disadvantages
6. Suitable When
7. Avoid When
8. SaaS Considerations
9. Quality Attributes
10. Common Technologies
11. Best Practices
12. Related Patterns
13. Related Quality Attributes
14. Summary

Optional, common: `Common Challenges`, and `Comparison with ...` sections.

**SaaS Concepts** (10)

1. Overview
2. Core Principles
3. SaaS Considerations
4. Quality Attributes
5. Common Technologies
6. Best Practices
7. Common Challenges
8. Related Concepts
9. Related Quality Attributes
10. Summary

**Technologies** (13)

1. Overview
2. Core Principles
3. SaaS Considerations
4. Quality Attributes
5. Advantages
6. Disadvantages
7. Common Technologies
8. Best Practices
9. Common Challenges
10. Alternatives
11. Related Concepts
12. Related Quality Attributes
13. Summary

Optional, common: `Key Concepts`, `Key Features`, `Common Use Cases`.

**Quality Attributes** (10)

1. Overview
2. Core Principles
3. SaaS Considerations
4. Quality Attribute Trade-offs
5. Common Technologies
6. Best Practices
7. Common Challenges
8. Related Concepts
9. Related Quality Attributes
10. Summary

**ADR Templates** (17)

1. Overview
2. Status
3. Context
4. Decision Drivers
5. Considered Options
6. Comparison of Alternatives
7. Decision
8. Rationale
9. Consequences
10. Risks
11. Mitigation Strategies
12. Impact on Quality Attributes
13. Related Technologies
14. Related Architectural Patterns
15. Review Date
16. References
17. Summary

## 4. Writing for retrieval

Documents are split by heading, and a single section may be retrieved and read on its own, without the rest of the document. So:

- **Make each section self-contained.** Name the subject in the section ("Tenant isolation at the database level ..."), not "it" or "as described above".
- **Keep sections focused.** The longest existing section has about 320 words. If a section grows much beyond that, split it with `###` subsections.
- **Length of a document**: about 800 to 1,400 words, like the existing ones. This is a guideline, not a rule.
- **Use the same term for the same concept** across documents (for example "tenant isolation", "multi-tenancy"). Spell out an acronym at first use in a document.
- **State trade-offs, not verdicts.** Say under which conditions something fits. Avoid "best" without a context.
- **Avoid statements that go out of date**: "latest version", years, current prices. If something is version-specific, name the version.
- **No first person, no instructions to the reader or to a model.** Documents are facts and reasoning.
- Be concrete in `SaaS Considerations`: say what changes for a multi-tenant system, and why.

## 5. Markdown mechanics

- Headings use `#` with a space after it. They are plain text: no bold, no code, no trailing punctuation. Leave a blank line before and after every heading and list.
- Unordered lists use `-`. Ordered lists use `1.`, `2.`, and so on.
- Use bold for key terms, sparingly. Use tables for comparisons (pipe tables with a header row).
- Fenced code blocks give a language when one applies (`json`, `dockerfile`), and `text` for plain text or formulas. Some existing blocks have no label. That is accepted, and CI does not enforce it.
- No images, no inline HTML, no emoji. Prefer ASCII. Symbols such as `→` or `€` are fine where they carry meaning.
- One paragraph per line. Do not wrap lines manually. There is no line-length limit.
- UTF-8, LF line endings, no BOM, no trailing whitespace. New and edited files end with a single newline (many existing files do not, and CI does not enforce it).

## 6. Repository-level documents

`README.md`, `ARCHITECTURE.md`, `CODING_STYLE.md`, `AGENTS.md`, and the files under `.github/` are **not part of the knowledge base**. The structure rules of section 3 do not apply to them. Retrieval should index only the five category folders (**Proposed**; implemented in `arch-ai-model`). Repository-level documents may use links, code blocks, and diagrams.

## 7. Adding, changing, and removing documents

### Adding a document

1. Choose the category. If none fits, stop and discuss it (see section 2).
2. Create the file with the required sections of the category, in order.
3. Write it following sections 1, 4, and 5.
4. Add the file to the **Contents** list of the README (CI checks that the list matches the files), and update the document counts in the README and in `ARCHITECTURE.md`. The word statistics in `ARCHITECTURE.md` are a snapshot and need not be updated.
5. If the evaluation scenarios already exist, check whether the new document changes the coverage group (`covered`, `partial`, `uncovered`) of any scenario (see `ARCHITECTURE.md`, section 6).
6. Open a pull request. Use a commit message such as `docs: add rate limiting document`, with the task ID when the work belongs to a task.

**Changing a document.** Keep the heading text of required sections unchanged. Do not change documents between the first and last run of a scored evaluation (see `ARCHITECTURE.md`, section 6).

**Renaming, moving, or removing a document.** A deliberate pull request that also updates the README and every evaluation scenario that references the document.

## 8. What CI checks

1. **Markdown lint** on every `.md` file, with the rules in `.markdownlint-cli2.jsonc`. A few rules are relaxed so that the existing documents pass.
2. **Structure** of every document in a category folder: it is in a known category folder, with no nested folders; the file name has no spaces; it has one `#` title (two in ADR Templates); all required `##` sections are present, with exact text, in order; and `Summary` is the last `##` section. Markdown files outside the category folders are rejected, except the repository-level documents.
3. **README contents:** the file list in the README matches the documents in the category folders, in both directions.
4. **Relative links** in all `.md` files point to files that exist.

The checks are in `scripts/check_docs.py`. When this file's required sections change, change the script in the same pull request.