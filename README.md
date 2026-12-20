# Introduction to Retrieval-Augmented Generation (RAG)

A hands-on learning project exploring how to build applications that answer questions using information retrieved from your own data.

This repository is for learning the core ideas behind Retrieval-Augmented Generation (RAG): prepare a collection of documents, find relevant information for a question, and give that context to a language model so its response is grounded in the source material.

> This is an independent learning repository and is not an official DataTalks.Club course repository. The project is inspired by the open [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) materials.

## What Is RAG?

A language model generates answers from patterns learned during training. It may not know about your private, recent, or specialized information. RAG addresses this by retrieving relevant content at question time and including it in the model's prompt.

```text
Documents → Prepare and index → Retrieve relevant passages
                                      ↓
Question → Build a prompt with context → Language model → Grounded answer
```

RAG does not retrain the language model. It provides useful source material as context for each request.

## Learning Objectives

By working through this project, you will learn to:

- Understand the components of a basic RAG pipeline
- Load and prepare a small document collection
- Retrieve relevant passages using search
- Construct prompts that include retrieved context
- Call a language model to generate an answer
- Inspect where retrieval or generation can fail
- Identify next steps such as embeddings, vector search, evaluation, and monitoring

## Getting Started

### Prerequisites

- Python 3.14
- [uv](https://docs.astral.sh/uv/)
- Basic Python and command-line experience
- An API key for a compatible language model provider when running LLM examples

### Install and run

The repository pins Python 3.14 in `.python-version` and declares its dependencies in `pyproject.toml`. From the repository root, sync the environment and launch the notebook server:

```bash
uv sync
uv run jupyter notebook
```

The scaffold also provides a console command:

```bash
uv run introduction-to-rag
```

It currently prints a greeting; the learning exercises and RAG pipeline can be added as the project develops.

Create a `.env` file for your provider credentials when needed:

```dotenv
OPENAI_API_KEY=your_api_key_here
```

Add `.env` to `.gitignore` and never commit API keys. If you use another OpenAI-compatible provider, configure its API key and base URL as documented by that provider.

## Suggested Learning Path

1. **Understand the problem:** Explore why a model needs external context to answer questions about a specific document collection.
2. **Prepare the data:** Load documents, inspect their structure, and decide what text should be searchable.
3. **Retrieve context:** Start with keyword search and examine which passages are returned for sample questions.
4. **Build the prompt:** Combine the question and retrieved passages, and ask the model to answer from that context.
5. **Test and improve:** Try questions with and without relevant source material; note unsupported answers and retrieval misses.
6. **Explore further:** Compare keyword and vector search, then learn about evaluation, monitoring, and production concerns.

## Core RAG Components

| Component | Purpose |
|---|---|
| Documents | The source material the application can use |
| Preparation | Cleans, structures, and optionally splits documents |
| Index | Makes document content searchable |
| Retrieval | Finds passages relevant to a user's question |
| Prompt | Supplies the question and retrieved context to the model |
| Generation | Produces a response using the supplied context |
| Evaluation | Checks retrieval relevance and answer quality |

## Example Questions to Explore

Use questions that can be answered from your chosen documents:

- What is the main topic of this document?
- Which steps does the source recommend?
- What evidence supports this answer?
- Is the answer present in the source, or should the system say it does not know?

For each experiment, record the question, retrieved passages, generated answer, and whether the answer is supported by the source.

## Project Structure

The repository is starting as a learning project. A simple structure for adding lessons and experiments is:

```text
.
├── README.md
├── data/          # Small public sample documents
├── notebooks/     # Guided experiments
└── src/           # Reusable project code
```

Only add data that you are allowed to share. Do not commit credentials, private documents, or other sensitive information.

## Learning Resources

- [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp) — free, hands-on course covering RAG, vector search, agents, evaluation, and monitoring
- [DataTalks.Club](https://datatalks.club/) — courses and community
- [OpenAI API documentation](https://platform.openai.com/docs/) — API reference for OpenAI users
- [uv documentation](https://docs.astral.sh/uv/) — Python project and environment management

## License

No license has been added yet. Until a license is provided, all rights are reserved by default. Add a license before inviting reuse or redistribution.
