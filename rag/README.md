# AI Methodologist

A Retrieval-Augmented Generation (RAG) assistant
for educational professionals in Kazakhstan.

EPAM Tech Orda — Generative AI Program
Module 3: Retrieval-Augmented Generation

## 1. Project Overview

AI Methodologist helps teachers find relevant
information in official educational regulations
of the Republic of Kazakhstan.

The application retrieves relevant document fragments
from a vector database and generates grounded answers
using a large language model.

## 2. Project Objectives

- Provide semantic search across educational regulations.
- Generate answers based on official documents.
- Reduce hallucinations and unsupported statements.
- Provide transparent source attribution.
- Distinguish responsibilities of professional roles.
- Demonstrate an end-to-end RAG architecture.

## 3. Target Audience

- School teachers
- Class teachers
- Methodologists
- School administrators
- Education professionals in Kazakhstan

## 4. Dataset

The Module 3 dataset consists of Order No. 130
dated April 6, 2020, concerning mandatory
documentation for educational professionals.

Official source:
https://old.adilet.zan.kz/rus/docs/V2000020317

The dataset contains original HTML and processed text.

| Parameter | Value |
|---|---|
| Source documents | 1 |
| Language | Russian |
| Regular chunks | 149 |
| Structured chunks | 9 |
| Total indexed chunks | 158 |
| Embedding dimensions | 1536 |
| Chunk size | 1500 characters |
| Chunk overlap | 200 characters |

Structured chunks preserve professional roles
and responsibilities from Appendix 3.

## 5. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python 3.12 |
| Database | PostgreSQL 16 |
| Vector extension | pgvector |
| Infrastructure | Docker Compose |
| Embedding model | text-embedding-3-small |
| Language model | gpt-4.1-mini |
| User interface | Streamlit |
| HTML parsing | BeautifulSoup and lxml |
| Database client | Psycopg |
| Version control | Git |

The RAG pipeline is implemented without LangChain
to demonstrate its underlying mechanisms.

## 6. System Architecture

### Indexing Pipeline

    HTML Documents
        |
    Document Parser
        |
    Chunking
        |
    Metadata Enrichment
        |
    Batch Embeddings
        |
    PostgreSQL + pgvector

### Retrieval and Generation Pipeline

    User Question
        |
    Query Expansion
        |
    Embedding Client
        |
    Query Routing
        |
    Semantic Search / Metadata Filtering
        |
    Context Builder
        |
    LLM Client
        |
    Answer with Sources

## 7. Implemented Features

- HTML document parsing.
- Fixed-size chunking with overlap.
- Structure-aware chunking.
- Metadata enrichment.
- Semantic vector search.
- Cosine similarity ranking.
- Batch embedding generation.
- Batch database insertion.
- Resumable regular document indexing.
- Educational abbreviation expansion.
- Rule-based query routing.
- Role-based metadata filtering.
- Grounded answer generation.
- Source attribution.
- Interactive Streamlit interface.

## 8. Installation and Setup

### Prerequisites

- Python 3.12
- Docker and Docker Compose
- OpenAI API key

Run all commands from the rag directory.

### Step 1: Create a virtual environment

    python3.12 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

### Step 2: Configure environment variables

    cp .env.example .env

Set your own OPENAI_API_KEY in the .env file.

Never commit API credentials to the repository.

### Step 3: Start PostgreSQL

    docker compose up -d
    docker compose ps

Wait until the database container is healthy.

### Step 4: Initialize the database

    docker compose exec -T db psql -U rag_user -d rag_db -v ON_ERROR_STOP=1 < sql/init.sql

### Step 5: Index the dataset

    python -m src.ingest --order 130 --batch-size 50

### Step 6: Index structured sections

    python -m src.ingest_structured

Run structured indexing only once on a fresh database.
Duplicate prevention is currently implemented only
for regular document indexing.

The expected total is 158 indexed chunks.

### Step 7: Start the application

    streamlit run app.py --server.address 127.0.0.1

Open http://localhost:8501 in your browser.

## 9. Example Questions

- Какие документы обязан вести учитель школы?
- Какие документы обязан вести классный руководитель?
- Обязательно ли составлять КСП?
- Можно ли вести документацию в электронном виде?
- Каким приказом утвержден перечень документов педагогов?

Out-of-domain test:

- Какая столица Франции?

The assistant should acknowledge insufficient
context when relevant information is unavailable.

## 10. Evaluation

The application was developed iteratively:

- V1.0: Naive RAG.
- V2.0: Structured chunking and query expansion.
- V2.1: Role-based metadata filtering.

Manual evaluation demonstrated improvements
in role-specific retrieval and answer accuracy.

Detailed evaluation results:

[Evaluation report](tests/evaluation.md)

## 11. Functional Requirements

- Process educational documents.
- Generate and store vector embeddings.
- Retrieve relevant document fragments.
- Generate context-aware answers.
- Display retrieved sources.
- Handle insufficient context.

## 12. Non-functional Requirements

- Reproducible local environment.
- Modular architecture.
- Secure API credential management.
- Transparent retrieval results.
- User-friendly interface.

## 13. Limitations

- The dataset is limited to Order No. 130.
- Structured parsing focuses on Appendix 3.
- Role detection relies on regular expressions.
- Complex tables are not fully supported.
- Evaluation is manual and limited in scope.
- Conversation history is not passed to the LLM.
- Generated answers may contain inaccuracies.
- Internet access and an OpenAI API key are required.
- Regulatory updates require dataset re-indexing.

The application is an educational prototype and
does not replace official regulatory documents
or professional legal advice.

## 14. Future Development

The following improvements are planned for
Module 4: Advanced RAG:

- Orders No. 399 and No. 500.
- Advanced table processing.
- Hybrid search.
- Reranking.
- Advanced query routing.
- Automated RAG evaluation.

## 15. Demonstration Video

[Watch the Module 3 RAG demonstration](https://drive.google.com/file/d/17FxkVSp-QEjTUczB-cMBKiJUvs4ST9m8/view?usp=drive_link)

## 16. Author

Anton Danchev

EPAM Tech Orda — Generative AI Program

Module 3: Retrieval-Augmented Generation

## Module 4 — Advanced RAG

### Overview

The original AI Methodologist RAG system
was enhanced through iterative,
measurement-driven retrieval optimization.

### Advanced Retrieval Techniques

- Domain-specific query expansion.
- Multi-role query detection.
- Soft metadata-aware ranking.
- PostgreSQL Russian full-text search.
- IDF-weighted lexical retrieval.
- Weighted Reciprocal Rank Fusion.
- Context-aware reranking.
- Semantic relevance gating.

### Evaluation Framework

The automated evaluation framework includes:

- 90 evaluation questions.
- 60 development questions.
- 30 holdout questions.
- 158 document chunks.
- 44 automated unit tests.
- Three repeated evaluations per final
  and baseline configuration.

### Experimental Results

| Metric | Baseline | Final | Development improvement |
|---|---:|---:|---:|
| Evidence Recall@5 | 0.7404 | 0.9808 | +32.47% |
| MRR@5 | 0.6330 | 0.8702 | +37.47% |
| Precision@5 | 0.2154 | 0.3731 | +73.21% |
| Rejection Rate | 0% | 75% | +75 pp |

Both predefined primary metrics exceeded
the 30% improvement target on development.

On the holdout dataset, Recall@5 improved
by 4.76%, MRR@5 by 11.72%, and Precision@5
by 35.29%.

All reported retrieval quality metrics
were reproducible across three runs.

### Research Report

See [ADVANCED_RAG_REPORT.md](ADVANCED_RAG_REPORT.md)
for the complete experimental methodology,
architecture changes, benchmark results,
limitations, and conclusions.

### Experimental Versions

| Version | Description |
|---|---|
| v2.1 | Original baseline |
| v2.2 | Advanced query routing |
| v2.3 | Hybrid search with weighted RRF |
| v2.4 | Context-aware reranking and relevance gating |

### Run Automated Tests

    python -m unittest discover -s tests -p "test_*.py" -v

### Run Evaluation

    python -m evaluation.benchmark \
        --name final-development \
        --split development \
        --top-k 5 \
        --output results/reproduced_dev.json

### Compare Experimental Results

    python -m evaluation.compare

All original experimental results are
preserved in the results directory.
