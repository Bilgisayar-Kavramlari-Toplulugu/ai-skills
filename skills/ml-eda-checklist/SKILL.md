---
name: ml-eda-checklist
description: Structured exploratory data analysis checklist for tabular datasets. Use when inspecting a new CSV, Parquet, or SQL dataset for missing values, target imbalance, schema traps, or data leakage before modeling.
license: MIT
compatibility: Works with any AI coding agent; no external binaries required.
metadata:
  category: data-science
  language: "en"
  tags: "eda,tabular,data-quality,leakage"
  author: "Bilgisayar-Kavramlari-Toplulugu"
  version: "1.1.0"
  maturity: "community"
  status: "active"
  last_verified: "2026-12"
---

# Tabular ML Exploratory Data Analysis Checklist (`ml-eda-checklist`)

Use this workflow before fitting any predictive model on tabular data so schema bugs, silent data leakage, and split mistakes are caught early.

## When to Use

- Exploring a newly received CSV, Parquet, Excel, or SQL table for classification, regression, or forecasting.
- Investigating suspiciously high offline validation scores that do not hold in production.
- **Do not use** for raw image/audio corpora, unstructured LLM text evaluation, or full model hyperparameter benchmarking.

## Step-by-Step Workflow

### 1. Lock the Prediction Moment & Split Boundary First
Before running any modeling transforms, ask: **"What exact information exists at prediction time?"**
- Identify the entity key (`user_id`, `order_id`, `patient_id`) and timestamp column (`event_time`, `created_at`).
- Choose the split strategy upfront:
  - **Time-ordered outcomes** -> strict chronological split (`TimeSeriesSplit` or cutoff date) with an explicit **purge/embargo `gap`** when label windows overlap (e.g., 7-day future churn windows require >=7 days gap between train end and validation start).
  - **Repeated entities** -> `GroupKFold` / entity-level split so the same entity never appears in both train and validation.
- **Inspection vs fitting boundary**: Coarse non-parametric inspection (dtypes, row count, schema errors, null counts) is safe before splitting; **every step that fits statistics** (imputation values, scalers, outlier caps, target encodings, PCA, SMOTE) **must be fit strictly inside training folds after splitting**.

### 2. Schema, Grain & Duplicate Audit
1. Verify **row grain**: what does one row represent? Check `df.duplicated().sum()` and duplicates on the primary entity key.
2. Check **dtypes**: catch numeric IDs parsed as `float64`, booleans stored as mixed strings (`"True"`, `"1"`, `"yes"`), and timestamps stored as `object`.
3. Verify **shape & memory**: confirm expected row count against source metadata (truncated exports often silently drop tail rows).

### 3. Missingness & Sentinel Audit
- Distinguish **structural missingness** (e.g., `discount_code` is null when no promo was used) from **sensor/pipeline failure**.
- Scan numeric and string columns for hidden sentinel codes (`-1`, `999`, `9999`, `1970-01-01`, `"N/A"`, `"unknown"`) that `.isna()` misses.
- Check whether missingness rate correlates strongly with the target — if yes, verify it is not caused by post-outcome logging.

### 4. Target & Feature Distribution Diagnostics
- **Classification**: record exact class counts and minority ratio; as a **default heuristic (adjust to domain cost)**, flag `<5%` minority class for stratified splits and `PR-AUC` / calibration rather than raw accuracy.
- **Regression**: inspect skew, heavy tails, zero-inflation, negative values, and extreme outliers (e.g., top/bottom `0.5%`, tunable to domain scale).
- **High-cardinality categoricals**: count unique values per column and compute train-vs-validation unseen category rate after splitting.
- **Constant / near-constant columns**: as a **default heuristic (adjust to domain signal)**, inspect columns where a single value exceeds `99.5%` of rows before dropping.

### 5. Leakage & Post-Outcome Red Flags
Review suspiciously predictive features against [leakage-red-flags.md](references/leakage-red-flags.md), and use [eda-snippets.md](references/eda-snippets.md) for quick pandas audit checks.

## Required EDA Summary Output

Present findings using these 5 concise blocks:
1. **Dataset Grain & Split Recommendation** (recommended CV/split rule, embargo/gap if temporal, and why)
2. **Schema & Sentinel Issues Found** (columns requiring casting or sentinel replacement)
3. **Missingness & Target Balance** (key rates + recommended evaluation metric)
4. **Leakage / High-Risk Features** (columns to drop or verify with domain owner)
5. **Immediate Next 3 Actions** (prioritized preprocessing steps fit inside train folds only)

## Example Test Prompts

- **Should trigger 1**: `"Inspect this customers.csv tabular dataset for missing values, sentinel codes, and data leakage before we train a churn model."`
- **Should trigger 2**: `"Our offline validation AUC is 0.99 on orders_parquet; audit the schema and split boundaries for target leakage."`
- **Should NOT trigger**: `"Fix the responsive grid layout bug in our React CSS file."`
