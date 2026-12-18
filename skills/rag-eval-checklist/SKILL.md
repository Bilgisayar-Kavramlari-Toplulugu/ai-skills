---
name: rag-eval-checklist
description: End-to-end RAG evaluation checklist separating retrieval metrics from generation faithfulness, golden dataset curation, and hallucination error sampling. Use when evaluating a RAG pipeline, comparing chunking or embedding changes, or debugging groundedness failures.
license: MIT
compatibility: Works with any AI coding agent; no external binaries required.
metadata:
  category: llm-and-agents
  language: "en"
  tags: "rag,evaluation,retrieval,groundedness"
  author: "Bilgisayar-Kavramlari-Toplulugu"
  version: "1.0.0"
  maturity: "community"
  status: "active"
  last_verified: "2026-12"
---

# RAG Evaluation Checklist (`rag-eval-checklist`)

Evaluate Retrieval-Augmented Generation systems by isolating retriever errors from generator errors so tuning changes target the actual bottleneck.

## When to Use

- Designing an offline evaluation suite for a RAG chatbot, Q&A assistant, or knowledge search pipeline.
- Comparing chunk sizes, overlap, hybrid search (BM25 + dense), rerankers, or prompt templates.
- **Do not use** for pure pre-training LLM benchmarks or tabular ML cross-validation.

## Step-by-Step Workflow

### 1. Curate a Stratified Golden Evaluation Set
- Collect **30–100 representative queries** sourced from real user questions plus edge cases (avoid synthetic-only self-generated questions that mirror chunk phrasing).
- Annotate each item with:
  1. `query`
  2. `expected_doc_ids` / `expected_evidence_spans`
  3. `expected_answer` (or key factual bullets)
  4. `query_type`: `single-hop`, `multi-hop`, `tabular/numeric`, and **`unanswerable` (>=15% negative queries)** to test abstention!

### 2. Evaluate Retrieval Independently First
Never blame the LLM when the right context was never retrieved. Fix `k` (e.g., `k=5` and `k=10`) and measure:
- **Context Recall@K**: fraction of required evidence spans present in top-K chunks (**higher is better**).
- **Context Precision@K / MRR**: whether relevant chunks rank above distracting noise (**higher is better**).
- If `Context Recall@K < 0.80`, tune chunking, metadata filters, hybrid retrieval, or reranking *before* changing the generator prompt.

### 3. Evaluate Generation Separately (With Gold vs Retrieved Context)
Run generation in two modes:
- **Oracle-context run** (feed gold chunks) vs **End-to-end run** (feed retrieved chunks) to quantify pure generator loss vs retriever loss.
- Measure:
  - **Faithfulness / Groundedness**: every claim in the answer is supported by the provided context (flag unsupported extrapolations as hallucinations).
  - **Answer Relevance**: directly answers the user question without fluff.
  - **Abstention Accuracy**: refuses cleanly on `unanswerable` queries instead of fabricating citations.

### 4. Structured Hallucination & Failure-Mode Sampling
- Never rely solely on an aggregate LLM-as-judge score. Manually inspect a **stratified sample of >= 20 failed or low-confidence answers** (plus 10% random passes) and tag each failure:
  1. `retrieval-miss` (right chunk missing from top-K)
  2. `chunk-boundary-split` (answer cut across two chunks)
  3. `distractor-confusion` (wrong version/year chunk misled the LLM)
  4. `extrinsic-hallucination` (model invented facts outside context)
  5. `citation-mismatch` (right answer, wrong `[doc_id]`)

### 5. Freeze Regression Gates Before Shipping
Record exact corpus snapshot hash, embedding model, chunk config, `top_k`, reranker, and LLM model ID. Block prompt/index rollouts if `Context Recall@K`, `Faithfulness`, or `Abstention Accuracy` regresses beyond noise.

## Output Format

1. **Dataset & Slice Summary** (query counts per slice, % unanswerable)
2. **Retrieval vs Generation Scorecard** (`Recall@K`, `MRR`, `Oracle Faithfulness`, `E2E Faithfulness`, `Abstention`)
3. **Failure Taxonomy Breakdown** (top 3 error buckets with concrete query examples)
4. **Prioritized Fix Plan** (retriever fixes before generator prompt tweaks)

## Example Test Prompts

- **Should trigger 1**: `"Design an evaluation suite for our company docs RAG pipeline to measure chunking changes and catch hallucinations."`
- **Should trigger 2**: `"Our RAG chatbot cites wrong policy clauses; how should we separate retrieval recall from generation faithfulness?"`
- **Should NOT trigger**: `"Set up a pyproject.toml with ruff and pytest for my Python CLI."`
