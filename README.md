# Generative AI Research

**Author:** Anton Danchev  
**Course:** EPAM Tech Orda — GenAI Master Program  
**Academic Year:** 2026–2027

## About This Project

This repository contains my research and practical
assignments for the EPAM Tech Orda GenAI Master Program.

The main goal of this project is to explore how
Generative AI can be used in real-world applications,
understand the basic AI concepts, and learn more
about AI tools and agents.

## Project Structure

### 1. GenAI Applications Research

[Read the research](research/genai_applications.md)

Research on five practical applications of Generative AI:

- AI in Education
- AI in Software Development
- AI in Customer Support
- AI in Document Processing
- Autonomous AI Agents

Each use case includes business value, technical
challenges, weak points, and existing implementations.

### 2. Generative AI Vocabulary

[View the vocabulary](vocabulary/genai_vocabulary.md)

A collection of 15 technical terms related to
Generative AI, with simple definitions and
practical examples.

### 3. Relationships Between AI Concepts

[View the diagram](visualization/genai_relationships.md)

A Mermaid diagram showing the relationships between
AI technologies, language models, prompts,
RAG, fine-tuning, and AI agents.

### 4. AI Agent Integration Experiment

[Read the experiment report](agents/agent_experiment.md)

A practical experiment integrating EPAM CodeMie AI Assistant
with a GitHub repository.

The experiment demonstrates:

- Connecting an AI agent to GitHub using a Personal Access Token.
- Reading repository content through the GitHub REST API.
- Reviewing technical documentation with AI assistance.
- Creating and updating files through the GitHub Contents API.
- Handling API errors, including invalid Base64 encoding.
- Using the Git Data API to retrieve complete file content.
- Implementing Human-in-the-Loop approval for repository changes.
- Evaluating AI agent reliability and technical limitations.

The experiment highlights the importance of human supervision,
error handling, and output validation in AI-assisted development.

### 5. AI Methodologist — RAG System (Module 3)

[View the RAG project](rag/README.md)

A practical Retrieval-Augmented Generation system
for educational regulations in Kazakhstan.

The system uses Python, PostgreSQL, pgvector,
OpenAI embeddings, and Streamlit.

### 6. Advanced RAG Research (Module 4)

[Read the research report](rag/ADVANCED_RAG_REPORT.md)

[View the evaluation framework](rag/evaluation/)

[View experimental results](rag/results/)

An iterative research project focused on
improving retrieval quality through:

- Advanced query expansion.
- Multi-role detection.
- Hybrid semantic and lexical retrieval.
- IDF weighting.
- Reciprocal Rank Fusion.
- Context-aware reranking.
- Relevance filtering.

Research highlights:

- 90 evaluation questions.
- 158 indexed document chunks.
- 44 automated unit tests.
- Four experimental architecture versions.
- 14 benchmark runs.
- Reproducible retrieval quality metrics.

| Metric | Development improvement | Holdout improvement |
|---|---:|---:|
| Evidence Recall@5 | +32.47% | +4.76% |
| MRR@5 | +37.47% | +11.72% |
| Precision@5 | +73.21% | +35.29% |

Both predefined primary metrics exceeded
the 30% improvement target on development.
Holdout evaluation confirmed positive,
although smaller, primary metric improvements.

## Technologies and Tools

- Generative AI
- Large Language Models (LLMs)
- Prompt Engineering
- Retrieval-Augmented Generation (RAG)
- Mermaid
- Markdown
- AI Agents and Tool Calling
- EPAM CodeMie
- Git and GitHub
- GitHub REST API
- Human-in-the-Loop

---

**EPAM Tech Orda | GenAI Master Program | 2026–2027**
