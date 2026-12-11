---
name: ml-model-benchmark
description: Fair and reproducible ML model benchmarking workflow for tabular and classical ML tasks. Use when comparing baseline vs candidate models, selecting cross-validation splits, avoiding metric traps, or reporting variance across folds.
license: MIT
compatibility: Works with any AI coding agent; no external binaries required.
metadata:
  category: machine-learning
  language: "en"
  tags: "benchmark,cross-validation,model-selection,evaluation"
  author: "bkt-ai-community"
  version: "1.0.0"
  maturity: "verified"
  status: "active"
  last_verified: "2026-12"
---

# Reproducible ML Model Benchmark (`ml-model-benchmark`)

Follow this protocol whenever comparing machine learning models so winners reflect real generalization rather than lucky random seeds, leaky preprocessing, or mismatched metrics.

## When to Use

- Selecting among candidate model families (e.g., Logistic Regression / Ridge vs Random Forest vs LightGBM / XGBoost / CatBoost vs MLP).
- Verifying whether feature engineering or hyperparameter tuning truly improved over a simple baseline.
- **Do not use** for pure exploratory data profiling (use `ml-eda-checklist` first).

## Benchmarking Rules

### 1. Establish a Non-Negotiable Baseline First
Always benchmark **both**:
1. A **trivial dummy baseline** (`DummyClassifier(strategy="most_frequent")` or `DummyRegressor(strategy="median")`).
2. A **fast linear/interpretable baseline** (Regularized Logistic Regression / Ridge / single shallow Decision Tree) inside an explicit `Pipeline`.

Never declare a complex gradient-boosted or neural model "good" without showing its delta over the linear baseline.

### 2. Freeze Identical Folds & Preprocessing Isolation
- Define **one shared CV splitter** (`StratifiedKFold`, `GroupKFold`, or `TimeSeriesSplit`) with a fixed `random_state` and pass the exact same fold indices to every candidate model.
- Wrap all imputers, encoders, scalers, and feature selectors inside `sklearn.pipeline.Pipeline` / `ColumnTransformer` (fit strictly on each training fold).
- Never tune hyperparameters on the final holdout test set; keep a locked test split untouched until model selection is complete.

### 3. Pick Primary + Secondary Metrics Aligned to Costs
- **Imbalanced classification**: prefer `PR-AUC` (`average_precision`) + `ROC-AUC` + `Brier score` (calibration) + thresholded `F1`/`Recall@K`, not raw accuracy.
- **Regression with outliers**: report both `MAE` (median-aligned) and `RMSE` (tail-sensitive), plus `R^2` or percentage error only when denominators are non-zero.
- **Operational metrics**: record **fit time (s)**, **inference latency per 1k rows**, and **peak memory / artifact size** alongside predictive quality.

### 4. Compare Mean ± Std Across Folds (Not Single Runs)
- Report `mean ± std` across at least 5 folds (or multiple rolling windows for time series).
- If Model A's improvement over Model B is smaller than `0.5 * std` across folds, treat them as statistically tied and prefer the simpler, faster, or better-calibrated model.

### 5. Reproducibility Metadata
Record exact dataset version/row count, split rule, random seed, library versions, and hardware notes alongside the results table.

## Benchmark Output Format

Return a markdown comparison table ordered from simplest baseline to most complex candidate:

| Model | Primary Metric (mean ± std) | Secondary Metric | Fit Time (s) | Notes |
|---|---|---|---|---|
| Dummy Baseline | ... | ... | ... | ... |
| Linear / Ridge Baseline | ... | ... | ... | ... |
| Candidate Model | ... | ... | ... | ... |

Follow the table with:
- **Winner & Confidence**: whether the gain over the linear baseline exceeds fold variance.
- **Calibration / Error Slice Check**: worst-performing subgroup or residual pattern to inspect next.
