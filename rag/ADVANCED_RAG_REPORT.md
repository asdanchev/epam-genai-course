# Advanced RAG: AI Methodologist Improvement

**Author:** Anton Danchev
**Course:** EPAM Tech Orda — Generative AI
**Module:** 4 — Advanced RAG
**Start date:** 2026-12-14
**Status:** Research kickoff

## 1. Research Objective

Improve the retrieval quality of an existing
RAG-based educational assistant for Kazakhstan.

The system must retrieve relevant regulatory
evidence and distinguish responsibilities
of different educational professionals.

## 2. Baseline System

- Application: AI Methodologist v2.1
- Git commit: 19ee528
- Git tag: v1.0-module3
- Dataset: Order No. 130
- Regular chunks: 149
- Structured chunks: 9
- Total chunks: 158
- Embedding model: text-embedding-3-small
- Embedding dimensions: 1536
- Database: PostgreSQL 16 with pgvector
- Python: 3.12.16

## 3. Business and User Value

Incorrect retrieval of regulatory requirements
may lead to incorrect recommendations concerning
mandatory educational documentation.

Accurate retrieval and professional role
disambiguation are therefore essential
for user trust and answer reliability.

## 4. Preliminary Findings

Initial diagnostic testing identified:

- Incomplete professional role detection.
- Confusion between school directors and deputies.
- Missing relevant structured sections for PMPC.
- Retrieval of irrelevant context for
  out-of-domain questions.
- Lack of automated retrieval evaluation.

Six of eight role-specific diagnostic questions
retrieved the expected structured section.

These observations are preliminary and do not
constitute the final baseline benchmark.

## 5. Evaluation Metrics

### Primary Metrics

- Recall@5: completeness of relevant evidence.
- MRR@5: ranking quality of relevant evidence.

### Secondary Metrics

- Precision@5.
- Retrieval latency.
- Out-of-domain rejection rate.

The target is a relative improvement of at least
30% in one primary metric.

## 6. Evaluation Methodology

The planned benchmark contains 90 questions:

- 18 direct role-specific questions.
- 18 paraphrased and abbreviation-based questions.
- 18 document-specific questions.
- 12 multi-role comparison questions.
- 12 general regulatory questions.
- 12 out-of-domain questions.

Questions will be annotated with relevant evidence.

Regular and structured chunks containing valid
evidence will both be considered during evaluation.

The dataset will be divided into development
and held-out evaluation subsets.

Out-of-domain questions will be evaluated separately
from Recall@5 and MRR@5.

Baseline and enhanced systems will be evaluated
using the same dataset, corpus, embedding model,
and retrieval limits.

## 7. Enhancement Hypotheses

Potential improvements include:

- Extended professional role detection.
- Multi-role query routing.
- Hybrid lexical and semantic retrieval.
- Metadata-aware reranking.
- Relevance-based context rejection.

The final enhancement approach will be selected
after automated baseline measurements.

## 8. Success Criteria

- At least 30% relative improvement in
  one primary metric.
- Reproducible automated measurements.
- Validation on held-out questions.
- Analysis of retrieval latency and trade-offs.
- Documented limitations and conclusions.

## 9. Experiment History

### Iteration 0 — Research Kickoff

Repository and database verified.
Existing architecture reviewed.
Preliminary retrieval issues identified.

Formal baseline evaluation is pending.

### Corpus Snapshot

- Exported chunks: 158
- Unique chunk keys: 158
- Duplicate chunk keys: 0
- Snapshot: evaluation/corpus.json
- SHA256:
  f16fa3ef0705b715f7ad36e74a8b1e98f9e2f371309b15ef7196572414cdacc4

The corpus snapshot will remain unchanged
during baseline and enhanced retrieval evaluation.

### Iteration 1 — Automated Baseline Evaluation

Date: 2026-12-14

The original v2.1 retrieval implementation
was evaluated without modifications.

Evaluation conditions:

- Dataset split: development
- Total questions: 60
- Answerable questions: 52
- Unanswerable questions: 8
- Retrieval limit: 5
- Corpus validation: PASS
- Metric unit tests: 11 passed
- Dataset SHA256:
  bcd597fbf5a897348cb12e0c780ff8cf502be8e3f26a8a80ea3d466d587a0925

#### Baseline Results

| Metric | Baseline |
|---|---:|
| Evidence Recall@5 | 0.7404 |
| MRR@5 | 0.6330 |
| Precision@5 | 0.2154 |
| Complete Evidence Rate | 0.7308 |
| Out-of-domain rejection rate | 0.0000 |
| False rejection rate | 0.0000 |
| Mean retrieval latency (ms) | 339.7228 |
| Median retrieval latency (ms) | 293.7766 |

#### Target Values

The minimum target is a 30% relative
improvement in at least one primary metric.

- Evidence Recall@5 target: approximately 0.9625
- MRR@5 target: approximately 0.8229

#### Initial Analysis

- 38 answerable questions retrieved complete evidence.
- 1 question retrieved partial evidence.
- 13 questions failed to retrieve relevant evidence.
- No out-of-domain questions were rejected.
- Retrieval ranking requires improvement.

The holdout dataset remains unused during
enhancement development.

Detailed results:
results/baseline_dev_k5.json

These measurements represent a single benchmark run.
Repeated evaluations are required to assess stability.

#### Retrieval Failure Analysis

The baseline error analysis identified several
architectural limitations:

1. Overly broad role detection patterns.
   Psychological consultation and correction
   services may be incorrectly classified as
   school psychologist responsibilities.

2. Hard metadata filtering.
   When a professional role is detected,
   other potentially relevant documents
   are excluded from retrieval.

3. Incomplete abbreviation expansion.
   Domain-specific abbreviations such as PMPC
   and internal school control are not expanded.

4. Semantic ambiguity.
   Vector similarity does not reliably
   distinguish document preparation from approval,
   document forms from regulatory requirements,
   or original provisions from amendments.

5. Weak exact-term retrieval.
   Appendix numbers and specific regulatory
   terminology require better lexical matching.

#### Planned Enhancement Iterations

Iteration 2:
Advanced query expansion and role-aware retrieval.

Iteration 3:
Hybrid semantic and lexical search using
PostgreSQL full-text search and
Reciprocal Rank Fusion (RRF).

Iteration 4:
Context-aware reranking and relevance filtering,
if required by the evaluation results.

Each iteration will be evaluated independently
using the same development dataset and metrics.

The holdout dataset will remain reserved
for final comparative evaluation.

### Iteration 2 — Advanced Query Routing

Date: 2026-12-14
Version: v2.2

#### Implemented Changes

- Extended professional role detection from
  four to nine categories.
- Added multi-role query detection.
- Introduced priority-based pattern matching
  to prevent overlapping role classifications.
- Extended abbreviation expansion from
  eight to fourteen entries.
- Replaced hard role filtering with soft
  metadata-aware ranking.
- Increased semantic candidate pool from
  10 to 20 documents.
- Reduced structured chunk bonus to 0.02.
- Introduced matching-role bonus of 0.15.

The corpus, embedding model, evaluation dataset,
and final retrieval limit remained unchanged.

#### Automated Tests

26 unit tests passed.

#### Evaluation Results

| Metric | Baseline | Enhanced v2.2 | Relative change |
|---|---:|---:|---:|
| Evidence Recall@5 | 0.7404 | 0.8750 | +18.18% |
| MRR@5 | 0.6330 | 0.7535 | +19.04% |
| Precision@5 | 0.2154 | 0.2731 | +26.79% |
| Complete Evidence Rate | 0.7308 | 0.8654 | +18.42% |
| Rejection Rate | 0.0000 | 0.0000 | N/A |
| False Rejection Rate | 0.0000 | 0.0000 | Unchanged |
| Mean latency (ms) | 339.7228 | 322.1044 | -5.19% |
| Median latency (ms) | 293.7766 | 301.6864 | +2.69% |

#### Qualitative Analysis

The enhanced role detection corrected failures
involving PMPC, correction centers, school
directors, and school psychologists.

Complete evidence retrieval increased from
38 to 45 answerable questions out of 52.

The number of complete retrieval failures
decreased from 13 to 6.

Query Q024 showed a ranking regression,
demonstrating that role-based ranking does
not improve every query.

Remaining failures involve specific document
requirements, appendix identification,
preschool regulations, and legal effective dates.

The system still retrieves irrelevant context
for out-of-domain questions.

The 30% primary metric improvement target
has not yet been achieved.

Latency measurements are based on single runs
and do not establish a reliable speed improvement.

#### Conclusion

Advanced query routing provides measurable
retrieval improvements without replacing
the embedding model or expanding the corpus.

The next iteration will investigate hybrid
semantic and lexical retrieval using
Reciprocal Rank Fusion.

Detailed results:
results/enhanced_v22_dev_k5.json

### Iteration 3 — Hybrid Search and Reciprocal Rank Fusion

Date: 2026-12-14
Version: v2.3

#### Motivation

The previous iteration improved role-aware
semantic retrieval but continued to miss exact
regulatory terminology and specific document
requirements.

#### Lexical Retrieval Experiments

PostgreSQL Russian full-text search was
evaluated using strict AND matching and
relaxed OR matching.

Initial experiments demonstrated that
frequent generic terms could dominate
lexical rankings.

An IDF-weighted retrieval method was
introduced to prioritize informative terms.

On four selected answerable diagnostic queries:

- Standard FTS MRR@10: 0.1607
- IDF-weighted FTS MRR@10: 0.5833

These diagnostic results are not representative
of the complete evaluation dataset.

#### Implemented Changes

- Added PostgreSQL Russian full-text search.
- Created a GIN full-text index.
- Implemented IDF-weighted lexical retrieval.
- Preserved role-aware semantic retrieval.
- Added weighted Reciprocal Rank Fusion.
- Semantic channel weight: 0.6.
- Lexical channel weight: 0.4.
- RRF smoothing constant: 60.
- Candidate limit: 20 per channel.
- Final retrieval limit: 5.

The embedding model and corpus remained unchanged.

#### Evaluation Results

| Metric | Baseline | v2.2 | v2.3 | Relative improvement |
|---|---:|---:|---:|---:|
| Evidence Recall@5 | 0.7404 | 0.8750 | 0.9423 | +27.27% |
| MRR@5 | 0.6330 | 0.7535 | 0.8340 | +31.75% |
| Precision@5 | 0.2154 | 0.2731 | 0.3385 | +57.15% |
| Complete Evidence Rate | 0.7308 | 0.8654 | 0.9423 | +28.94% |
| Rejection Rate | 0.0000 | 0.0000 | 0.0000 | N/A |
| False Rejection Rate | 0.0000 | 0.0000 | 0.0000 | Unchanged |
| Mean latency (ms) | 339.7228 | 322.1044 | 398.4498 | +17.29% |
| Median latency (ms) | 293.7766 | 301.6864 | 345.0325 | +17.45% |

#### Qualitative Analysis

Hybrid retrieval significantly improved
exact regulatory terminology retrieval.

Complete evidence was retrieved for
49 out of 52 answerable questions,
compared with 38 in the baseline.

Complete retrieval failures decreased
from 13 to 3, a reduction of 76.92%.

However, Q001 and Q021 demonstrated
regressions compared with v2.2.

The hybrid implementation increased
retrieval latency in the observed runs.

The IDF implementation computes corpus
statistics during retrieval, which may
limit scalability for larger collections.
The weighted search currently scans the
corpus rather than benefiting directly
from the GIN index.

Lexical scores may also be misleading
when query terms absent from the corpus
are excluded from score normalization.

Out-of-domain rejection remains unresolved.

#### Conclusion

The primary MRR@5 metric improved by
31.75% relative to the original baseline.

The predefined 30% improvement target
has been reached on the development dataset.

Independent holdout evaluation and
stability verification remain necessary.

Detailed results:
results/enhanced_v23_dev_k5.json

### Iteration 4 — Context-aware Reranking and Relevance Filtering

Date: 2026-12-14
Version: v2.4

#### Motivation

The hybrid retrieval iteration achieved
the required MRR improvement but introduced
regressions in several previously successful
queries.

Additionally, out-of-domain queries continued
to receive irrelevant context.

#### Implemented Changes

- Reduced RRF smoothing constant from 60 to 10.
- Added final role matching bonus of 0.015.
- Introduced query-level cosine similarity
  threshold of 0.30.
- Corrected IDF normalization to account for
  query terms absent from the corpus.
- Added eight reranking unit tests.

Threshold selection was based exclusively
on development dataset diagnostics.

#### Automated Tests

41 unit tests passed.

#### Evaluation Results

| Metric | Baseline | v2.4 | Relative change |
|---|---:|---:|---:|
| Evidence Recall@5 | 0.7404 | 0.9808 | +32.47% |
| MRR@5 | 0.6330 | 0.8702 | +37.47% |
| Precision@5 | 0.2154 | 0.3731 | +73.21% |
| Complete Evidence Rate | 0.7308 | 0.9808 | +34.21% |
| Rejection Rate | 0.0000 | 0.7500 | N/A |
| False Rejection Rate | 0.0000 | 0.0000 | Unchanged |
| Mean latency (ms) | 339.7228 | 393.9309 | +15.96% |
| Median latency (ms) | 293.7766 | 361.0734 | +22.91% |

#### Qualitative Analysis

Complete evidence was retrieved for
51 out of 52 answerable development questions.

Complete retrieval failures decreased
from 13 to 1, representing a 92.31%
reduction relative to the baseline.

The regressions observed in Q001 and Q021
were addressed.

Q032 returned to the first ranking position.

Six out of eight out-of-domain queries
were successfully rejected.

No answerable development queries
were incorrectly rejected.

#### Remaining Limitations

- Q039 remains a complete retrieval failure.
- Semantically related but unsupported
  questions may still pass the relevance gate.
- The final iteration combines several changes,
  so their individual contributions were not
  isolated through ablation experiments.
- Retrieval latency increased compared
  with the original baseline.
- Retrieval metrics do not directly measure
  generated answer correctness.
- The dataset has not undergone independent
  human annotation review.

#### Conclusion

Both predefined primary metrics exceeded
the required 30% relative improvement
on the development dataset.

Further retrieval optimization is stopped
to reduce the risk of overfitting.

Version v2.4 is selected for final
holdout evaluation.

Detailed results:
results/enhanced_v24_dev_k5.json

#### End-to-End Control Flow Verification

Three additional unit tests verify that:

- Rejected queries do not trigger LLM generation.
- Empty questions are rejected before retrieval.
- Accepted queries pass retrieved evidence
  to the language model.

Total automated unit tests: 44.

These tests use mocked components and verify
application control flow rather than generated
answer factual correctness.

The final retrieval configuration is frozen
before holdout evaluation.

## Final Evaluation

### Experimental Conditions

The final retrieval architecture was frozen
before holdout evaluation.

Baseline and final versions were evaluated
under identical conditions:

- Corpus: 158 document chunks.
- Dataset: 90 evaluation questions.
- Development split: 60 questions.
- Holdout split: 30 questions.
- Answerable questions: 78.
- Out-of-domain questions: 12.
- Embedding model: text-embedding-3-small.
- Retrieval limit: 5.
- Identical evaluation metrics.
- Three benchmark runs per version and split.

The baseline was executed from a separate
Git worktree to preserve the original
retrieval implementation.

Dataset and corpus checksums, embedding
model, retrieval limit, and question IDs
were verified by the comparison script.

### Frozen Experimental Versions

| Version | Commit | Description |
|---|---|---|
| v2.1 | c178448 | Original retrieval baseline |
| v2.2 | bd5890b | Advanced query routing |
| v2.3 | 02ae3a9 | Hybrid retrieval |
| v2.4 | 0ad8229 | Final adaptive retrieval |

### Development Results

| Metric | Baseline | Final | Relative change |
|---|---:|---:|---:|
| Evidence Recall@5 | 0.7404 | 0.9808 | +32.47% |
| MRR@5 | 0.6330 | 0.8702 | +37.47% |
| Precision@5 | 0.2154 | 0.3731 | +73.21% |
| Complete Evidence Rate | 0.7308 | 0.9808 | +34.21% |
| Rejection Rate | 0.0000 | 0.7500 | +75 pp |
| False Rejection Rate | 0.0000 | 0.0000 | Unchanged |
| Mean latency (ms) | 311.7919 | 387.6947 | +24.34% |
| Median latency (ms) | 289.7469 | 363.2349 | +25.36% |

Both predefined primary metrics exceeded
the required 30% relative improvement
on the development dataset.

### Holdout Results

| Metric | Baseline | Final | Relative change |
|---|---:|---:|---:|
| Evidence Recall@5 | 0.8077 | 0.8462 | +4.76% |
| MRR@5 | 0.7000 | 0.7821 | +11.72% |
| Precision@5 | 0.2615 | 0.3538 | +35.29% |
| Complete Evidence Rate | 0.8077 | 0.8462 | +4.76% |
| Rejection Rate | 0.0000 | 0.5000 | +50 pp |
| False Rejection Rate | 0.0000 | 0.0000 | Unchanged |
| Mean latency (ms) | 322.8557 | 374.4641 | +15.98% |
| Median latency (ms) | 291.2051 | 363.0135 | +24.66% |

The holdout evaluation confirmed positive
generalization to previously unused questions.

However, neither predefined primary metric
achieved a 30% relative improvement on holdout.

The secondary Precision@5 metric improved
by 35.29%.

The smaller holdout gains suggest that
development results should not be interpreted
as unbiased estimates of generalization.

No retrieval parameters were modified after
the holdout evaluation.

## Stability and Reproducibility

Each baseline and final evaluation was
repeated three times on both dataset splits.

All retrieval quality metrics produced
identical results across repeated runs
to the reported numerical precision.

| Metric | Baseline Dev SD | Final Dev SD | Baseline Holdout SD | Final Holdout SD |
|---|---:|---:|---:|---:|
| Recall@5 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| MRR@5 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| Precision@5 | 0.000000 | 0.000000 | 0.000000 | 0.000000 |
| Rejection Rate | 0.000000 | 0.000000 | 0.000000 | 0.000000 |

The observed quality improvements exceed
the measured run-to-run fluctuations.

This demonstrates technical reproducibility,
but does not establish statistical significance
across the population of possible questions.

Latency varied between runs because retrieval
includes an external embedding API request
and local database processing.

The final system increased average retrieval
latency while remaining below 400 milliseconds
on average across the evaluated configurations.

## Overall Retrieval Performance

Across the complete dataset:

- Complete evidence retrieval increased
  from 59 to 73 out of 78 answerable questions.
- Complete retrieval failures decreased
  from 18 to 5.
- Complete retrieval failures were reduced
  by approximately 72.22%.
- Eight of twelve out-of-domain questions
  were successfully rejected.
- No answerable questions were rejected.

These combined results include the development
dataset and should therefore be treated
as descriptive rather than independent
generalization estimates.

## Final Architecture

The enhanced retrieval pipeline consists of:

1. Domain-specific abbreviation expansion.
2. Multi-role query detection.
3. Dense semantic retrieval using pgvector.
4. Role-aware semantic candidate ranking.
5. Russian lexical retrieval with IDF weighting.
6. Weighted Reciprocal Rank Fusion.
7. Query-level semantic relevance gating.
8. Final role-aware reranking.
9. Grounded answer generation using retrieved
   evidence.

### Final Configuration

| Parameter | Value |
|---|---:|
| Semantic channel weight | 0.60 |
| Lexical channel weight | 0.40 |
| RRF smoothing constant | 10 |
| Semantic role bonus | 0.15 |
| Structured chunk bonus | 0.02 |
| Final role bonus | 0.015 |
| Minimum query similarity | 0.30 |
| Candidate limit per channel | 20 |
| Final retrieval limit | 5 |

## Research Limitations

- The corpus contains a single regulatory
  document and its associated appendices.
- The evaluation dataset has not undergone
  independent human annotation review.
- Development and holdout questions may
  cover overlapping underlying facts.
- The holdout dataset contains only
  26 answerable and four unanswerable questions.
- Retrieval metrics do not directly measure
  generated answer correctness or faithfulness.
- The relevance gate cannot reliably reject
  all unsupported but semantically related
  questions.
- IDF statistics are calculated at query time,
  limiting scalability for larger corpora.
- Several architectural changes were evaluated
  together rather than through isolated
  ablation studies.
- Repeated runs measure technical stability,
  not uncertainty caused by dataset sampling.

## Final Conclusions

This project demonstrates an iterative,
measurement-driven approach to improving
an existing Retrieval-Augmented Generation
system.

The original architecture was systematically
evaluated using a purpose-built dataset
and automated retrieval metrics.

Four experimental versions were preserved,
allowing the effects of successive retrieval
enhancements to be measured and documented.

The final architecture achieved:

- A 32.47% improvement in Evidence Recall@5
  on the development dataset.
- A 37.47% improvement in MRR@5
  on the development dataset.
- A 35.29% improvement in Precision@5
  on the holdout dataset.
- Positive improvements in both primary
  metrics on the holdout dataset.
- Improved out-of-domain rejection without
  false rejection in the evaluated datasets.
- Stable retrieval quality across repeated
  benchmark executions.
- 44 successfully executed automated unit tests.

The predefined 30% improvement objective
was achieved for both primary metrics on
development, but not on independent holdout
evaluation.

Nevertheless, the holdout results support
the conclusion that the enhanced retrieval
architecture provides measurable improvements
beyond the development questions.

The improvements were achieved without
replacing the embedding model, expanding
the document corpus, or introducing
additional LLM-based reranking calls.

The resulting system offers higher-quality
evidence retrieval at the cost of a moderate
increase in retrieval latency.

## Reproduction

Run all automated unit tests:

    python -m unittest discover -s tests -p "test_*.py" -v

Run the development benchmark:

    python -m evaluation.benchmark \
        --name final-development \
        --split development \
        --top-k 5 \
        --output results/reproduced_dev.json

Run the holdout benchmark:

    python -m evaluation.benchmark \
        --name final-holdout \
        --split holdout \
        --top-k 5 \
        --output results/reproduced_holdout.json

Reproduce the comparative statistical analysis:

    python -m evaluation.compare

The comparison script uses the preserved
benchmark results in the results directory.

## Supporting Research Artifacts

- evaluation/corpus.json
- evaluation/dataset.json
- evaluation/metrics.py
- evaluation/benchmark.py
- evaluation/compare.py
- results/baseline_dev_k5.json
- results/enhanced_v22_dev_k5.json
- results/enhanced_v23_dev_k5.json
- results/enhanced_v24_dev_k5.json
- results/baseline_holdout_k5.json
- results/final_holdout_k5.json
- results/stability_*.json
- results/final_comparison.json
- tests/

