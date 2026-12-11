---
name: ml-eda-checklist
description: Structured exploratory data analysis checklist for tabular datasets. Use when inspecting a new CSV, Parquet, or SQL dataset for missing values, target imbalance, schema traps, or data leakage before modeling.
license: MIT
compatibility: Works with any AI coding agent; no external binaries required.
metadata:
  category: data-science
  language: "en"
  tags: "eda,tabular,data-quality,leakage"
  author: "bkt-ai-community"
  version: "1.0.0"
  maturity: "verified"
  status: "active"
  last_verified: "2026-12"
---

# Tabular ML Exploratory Data Analysis Checklist (`ml-eda-checklist`)

Use this workflow before fitting any predictive model on tabular data so schema bugs, silent data leakage, and split mistakes are caught early.

## When to Use

- Exploring a newly received CSV, Parquet, Excel, or SQL table for classification, regression, or forecasting.
- Investigating suspiciously high offline validation scores that do not hold in production.
- **Do not use** for raw image/audio corpora or unstructured LLM text evaluation.

## Step-by-Step Workflow

### 1. Lock the Prediction Moment & Split Boundary First
Before computing global statistics, ask: **"What exact information exists at prediction time?"**
- Identify the entity key (`user_id`, `order_id`, `patient_id`) and timestamp column (`event_time`, `created_at`).
- Decide the split strategy upfront:
  - **Time-ordered outcomes** -> strict chronological split (never random `train_test_split`).
  - **Repeated entities** -> `GroupKFold` / entity-level split so the same entity never appears in both train and validation.
- Inspect raw data *after* splitting when computing imputation stats, scalers, or target encodings.

### 2. Schema, Grain & Duplicate Audit
1. Verify **row grain**: what does one row represent? Check `df.duplicated().sum()` and duplicates on the primary entity key.
2. Check **dtypes**: catch numeric IDs parsed as `float64`, booleans stored as mixed strings (`"True"`, `"1"`, `"yes"`), and timestamps stored as `object`.
3. Verify **shape & memory**: confirm expected row count against source metadata (truncated exports often silently drop tail rows).

### 3. Missingness & Sentinel Audit
- Distinguish **structural missingness** (e.g., `discount_code` is null when no promo was used) from **sensor/pipeline failure**.
- Scan numeric columns for hidden sentinel codes (`-1`, `999`, `9999`, `1970-01-01`, `"N/A"`, `"unknown"`) that `.isna()` misses.
- Check whether missingness rate correlates strongly with the target — if yes, verify it is not caused by post-outcome logging!

### 4. Target & Feature Distribution Diagnostics
- **Classification**: record exact class counts and minority ratio; flag `<5%` minority class for stratified splits and PR-AUC / F1 / calibration rather than raw accuracy.
- **Regression**: inspect skew, heavy tails, zero-inflation, negative values, and extreme outliers (top/bottom 0.5%).
- **High-cardinality categoricals**: count unique values per column and compute train-vs-validation unseen category rate.
- **Constant / near-constant columns**: drop or flag columns where one value exceeds 99.5% of rows.

### 5. Leakage & Post-Outcome Red Flags
Review every high-correlation feature against [leakage-red-flags.md](references/leakage-red-flags.md) before accepting it into the baseline feature set.

## Required EDA Summary Output

Present findings using these 5 concise blocks:
1. **Dataset Grain & Split Recommendation** (recommended CV/split rule and why)
2. **Schema & Sentinel Issues Found** (columns requiring casting or sentinel replacement)
3. **Missingness & Target Balance** (key rates + recommended evaluation metric)
4. **Leakage / High-Risk Features** (columns to drop or verify with domain owner)
5. **Immediate Next 3 Actions** (prioritized preprocessing steps before baseline training)
