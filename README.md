# ArchAI Knowledge Base

This repository contains the knowledge base used by the Retrieval-Augmented Generation (RAG) component of **ArchAI**, an AI-assisted software architecture design framework for cloud-native SaaS applications. ArchAI is a dissertation project.

The documents give Large Language Models reliable, structured, domain-specific information, so that generated architecture recommendations are grounded in established principles and best practices instead of relying only on the model's internal knowledge. This improves accuracy, consistency, explainability, and traceability.

## Contents

25 documents in 5 categories. Names are shown exactly as they appear in the repository.

```
Architecture Patterns/
    EventDriven.md
    HexagonalArchitecture.md
    LayeredArchitecture.md
    Microservices.md
    ModularMonolith.md

SaaS Concepts/
    API-Gateway.md
    Authentication.md
    Authorization.md
    Billing.md
    Multi-tenancy.md
    Tenant-isolation.md

Technologies/
    Docker.md
    Kubernetes.md
    PostgreSQL.md
    RabbitMQ.md
    Redis.md

Quality Attributes/
    Availability.md
    Cost-Optimization.md
    Maintainability.md
    Scalability.md
    Security.md

ADR Templates/
    Authentication-strategy.md
    Caching-strategy.md
    Database-selection.md
    Deployment-strategy.md
```

Folder names contain spaces, and file names mix two styles (`LayeredArchitecture.md`, `Tenant-isolation.md`). They are kept as they are, because other parts of ArchAI refer to documents by path. The convention for new documents is in [CODING_STYLE.md](CODING_STYLE.md).

## Categories

| Category | Documents | What each document covers |
|---|---|---|
| Architecture Patterns | 5 | Overview, core principles, advantages and disadvantages, when to use and when to avoid the pattern, SaaS considerations, related patterns |
| SaaS Concepts | 6 | Overview, core principles, SaaS considerations, common technologies, best practices, common challenges |
| Technologies | 5 | Overview, advantages and disadvantages, alternatives, SaaS considerations, best practices, common challenges |
| Quality Attributes | 5 | Overview, core principles, SaaS considerations, trade-offs with other quality attributes, best practices, common challenges |
| ADR Templates | 4 | A reusable Architecture Decision Record for a common decision: status, context, decision drivers, considered options, comparison of alternatives, decision, rationale, consequences, risks, mitigation, impact on quality attributes, review date |

Every document in a category follows the same section structure. This makes semantic chunking by heading reliable. The exact required sections are listed in [CODING_STYLE.md](CODING_STYLE.md).

## How it is used

The knowledge base supports these ArchAI tasks:

- software requirements analysis
- architecture pattern recommendation
- technology recommendation
- SaaS architecture guidance
- quality attribute analysis
- architecture trade-off explanation
- Architecture Decision Record (ADR) generation

The `arch-ai-model` repository is designed to build its retrieval index from this repository at a **pinned commit**, so that every evaluation run can state exactly which version of the knowledge it used. For that reason, documents are not renamed or moved without a good reason. See [ARCHITECTURE.md](ARCHITECTURE.md).

This repository is intended for retrieval by the RAG pipeline. It is not comprehensive software architecture documentation.

## Scope

The knowledge base focuses on early-stage software architecture design for modern cloud-native SaaS applications. Topics outside this scope are intentionally excluded, to keep retrieved context relevant and reduce noise during generation.

## Contributing

- Read [CODING_STYLE.md](CODING_STYLE.md) before writing or changing a document.
- Work on a branch and open a pull request. The default branch is `main`.
- Pull requests are checked by CI: Markdown lint, the required sections of each category, and relative links.
- Coding agents also follow [AGENTS.md](AGENTS.md).

## Related repositories

| Repository | Role |
|---|---|
| [arch-ai-model](https://github.com/Vasile07/arch-ai-model) | RAG pipeline, model server, and evaluation harness that use this knowledge base |
| [arch-ai-api](https://github.com/Vasile07/arch-ai-api) | Backend |
| [arch-ai-fe](https://github.com/Vasile07/arch-ai-fe) | Frontend |
| [arch-ai-workspace](https://github.com/Vasile07/arch-ai-workspace) | Orchestration workspace: rules, tasks, plans, decisions |

## License

This repository is intended for academic research as part of the ArchAI dissertation project.