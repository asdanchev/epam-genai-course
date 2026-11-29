# AI Methodologist — RAG-based Educational Assistant

## 1. Project Overview

AI Methodologist is a Retrieval-Augmented Generation
(RAG) application designed to help teachers in Kazakhstan
find relevant information in official educational regulations.

The system provides context-aware answers based on
retrieved documents rather than relying solely on
the knowledge of a large language model.

## 2. Project Objectives

- Provide semantic search across educational documents.
- Generate answers grounded in official sources.
- Display references to retrieved documents.
- Reduce hallucinations and unsupported statements.
- Demonstrate a complete RAG architecture.

## 3. Target Audience

- School teachers
- Methodologists
- School administrators
- Education professionals in Kazakhstan

## 4. Dataset

The dataset will contain selected official educational
regulations of the Republic of Kazakhstan, including:

- Order No. 399 — Standard educational curricula.
- Order No. 500 — Standard educational plans.

Each document chunk will contain metadata:

- Document title
- Document number
- Section
- Source URL
- Language
- Document version

## 5. Technology Stack

- Python 3.12
- PostgreSQL with pgvector
- Docker Compose
- OpenAI Embeddings API
- OpenAI LLM API
- Streamlit
- Git

## 6. System Architecture

### Indexing Pipeline

Documents -> Text chunks -> Embeddings -> Vector database

### Retrieval and Generation Pipeline

User question -> Query embedding -> Vector search
-> Retrieved context -> LLM -> Answer with references

## 7. Functional Requirements

- Import and process educational documents.
- Generate and store vector embeddings.
- Retrieve relevant document chunks.
- Generate context-aware answers.
- Display source references.
- Handle questions with insufficient context.

## 8. Non-functional Requirements

- Reproducible local environment.
- Modular Python architecture.
- Secure API key management.
- Multilingual document support.
- Clear and user-friendly interface.

## 9. Limitations

- The system uses a limited educational dataset.
- Answers depend on document quality and retrieval accuracy.
- Internet access is required for external AI APIs.
- The system does not replace official legal consultation.
- Regulatory updates require dataset re-indexing.

## 10. Demonstration

Video: To be added after implementation.

## 11. Author

Anton Danchev

EPAM Tech Orda — Generative AI Program

Module 3: Retrieval-Augmented Generation
