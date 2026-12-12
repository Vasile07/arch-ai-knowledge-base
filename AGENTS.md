# AGENTS.md: arch-ai-knowledge-base

Instructions for any AI coding agent (Codex, Claude, Copilot, or others) working in this repository. If you are working from the ArchAI workspace (`arch-ai-workspace`), its `AGENTS.md` also applies; where they conflict, the workspace file wins.

## Read first

1. `README.md`: what is in the repository
2. `ARCHITECTURE.md`: how the documents are consumed, why paths are stable, what is Decided, Proposed, and Open
3. `CODING_STYLE.md`: the required structure of each document, and how to write them
4. One or two existing documents of the same category, as examples

## What this repository is

Markdown documents only. They are the content that ArchAI's retrieval step draws on, so the model's answers are grounded in them. The `arch-ai-model` repository builds its index from this repository at a pinned commit. File paths and the heading text of required sections matter, because other parts of the project depend on them.

## Commands

```powershell
npx --yes markdownlint-cli2@0.24.2
python scripts/check_docs.py
```

Run both before opening or updating a pull request. Never claim that they pass without having run them. If Node.js or Python is missing, say so and stop; do not install software yourself.

## Rules

### Content

- **Write original text.** Never copy text from books, articles, websites, or documentation.
- **Never invent facts, sources, citations, quotes, or version numbers.** The documents ground the model's answers, so a wrong statement here spreads into every answer that retrieves it. If you are not sure that a technical claim is correct, do not state it as fact. List it under "Risks, limitations, and what CI does not cover" in the pull request, so the human can check it.
- **Do not use evaluation material as a source.** Do not write or change documents using evaluation scenarios or their reference answers (in `arch-ai-model/eval/`). The references must stay independent of the knowledge base.
- Follow `CODING_STYLE.md`: the required `##` sections of the category (exact text, in order), `Summary` last, the principles and the retrieval-oriented writing rules.
- Documents belong in one of the five existing category folders. Do not create a new category or a nested folder.

### Structure and stability

- **Never rename, move, or delete a document, and never change the heading text of a required section,** unless the task says so. If a task requires it, the plan must also cover the README and every evaluation scenario that references the document.
- **Do not change documents while a scored evaluation is running.** If the task or the context suggests one is in progress, stop and ask (see `ARCHITECTURE.md`, section 6).
- When you add or remove a document, update the **Contents** list of the README and the document counts in the README and in `ARCHITECTURE.md`. CI checks that the README list matches the files.
- If a change alters the structure rules, update `CODING_STYLE.md` and `scripts/check_docs.py` in the same pull request.
- **Do not weaken the lint configuration or the check script to make CI pass,** unless the task says so. Fix the content instead.

### Git and pull requests

- The default branch is `main`. Do not assume.
- Work on a branch named `T-NNN-short-name`. **Never commit directly to `main`.** Small, focused commits. Do not force-push, rewrite published history, or merge.
- Commit messages and pull request titles use conventional commits, with the task ID: `docs: add rate limiting document (T-NNN)`.
- Fill in the pull request template honestly. Open pull requests as drafts, and mark one ready only when CI is green.

### General

- This repository is public. Never commit secrets, personal data, or content from the private `arch-ai-paper` repository.
- Do not invent decisions. Items marked Open or Proposed in any document are not decided. Ask, or put the question in the plan.
- Implement only what the task and its plan say. If something outside the plan seems necessary, stop and ask.
- Ask when requirements are ambiguous. Be explicit about uncertainty and limitations.