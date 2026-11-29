# RAG System Evaluation

## 1. Evaluation Objective

The objective is to evaluate retrieval relevance,
answer accuracy, source attribution, and grounding.

## 2. Development Iterations

### Version 1.0 — Naive RAG

- Fixed-size chunking
- Vector similarity search
- LLM-based answer generation
- Source attribution

Identified issues:

- Incorrect document dates.
- Mixed responsibilities of teachers and administrators.
- Incorrect interpretation of educational abbreviations.

### Version 2.0 — Enhanced RAG

Improvements:

- Batch embedding generation.
- Batch database insertion.
- Resumable indexing.
- Structure-aware chunking.
- Extended document metadata.
- Query expansion.
- Metadata-aware ranking.

Results:

- Improved document attribution.
- Correct interpretation of educational abbreviations.
- Improved role-specific answers.

However, some professional responsibilities
were still incorrectly combined.

### Version 2.1 — Role-based Metadata Filtering

Improvements:

- Rule-based query routing.
- Professional role detection.
- Metadata filtering.
- Role-specific context retrieval.

## 3. Manual Evaluation Results

| Test | V1.0 | V2.0 | V2.1 |
|---|---|---|---|
| Teacher responsibilities | Fail | Partial | Pass |
| Mandatory short-term lesson plan | Fail | Pass | Pass |
| Class teacher responsibilities | Not tested | Pass | Pass |
| Document date accuracy | Fail | Pass | Pass |
| Out-of-domain question | Pass | Not tested | Pass |

## 4. Retrieval Results

Teacher responsibilities:

- Retrieved chunks: 1
- Cosine similarity: 0.6136
- Role: Subject teachers

Class teacher responsibilities:

- Retrieved chunks: 1
- Cosine similarity: 0.7063
- Role: Class teacher

## 5. Indexing Performance

- Regular chunks: 149
- Structured chunks: 9
- Total indexed chunks: 158
- Embedding dimensions: 1536
- Batch size: 50

Observed indexing performance:

- 139 new chunks indexed in 2.51 seconds.
- Previously indexed chunks were skipped successfully.

## 6. Limitations

- Evaluation was performed manually on a limited test set.
- Role detection relies on regular expressions.
- Structured parsing currently targets Appendix 3.
- Complex tables are not fully supported.
- Source attribution is not automatically validated.
- LLM-generated answers may contain inaccuracies.
- The dataset is limited to Order No. 130.

## 7. Conclusion

The evaluation demonstrates that structure-aware
chunking, query expansion, and metadata filtering
can improve the accuracy of a baseline RAG system.

Further improvements, including hybrid search,
reranking, advanced table processing, and automated
evaluation, are planned for the Advanced RAG module.
