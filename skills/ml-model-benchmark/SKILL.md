---
name: ml-model-benchmark
description: Fair and reproducible ML model benchmarking workflow for tabular and classical ML tasks. Use when comparing baseline vs candidate models, selecting cross-validation splits, avoiding metric traps, or reporting variance across folds.
license: MIT
compatibility: Works with any AI coding agent; no external binaries required.
metadata:
  category: machine-learning
  language: "en"
  tags: "benchmark,cross-validation,model-selection,evaluation"
  author: "Bilgisayar-Kavramlari-Toplulugu"
  version: "1.1.0"
  maturity: "community"
  status: "active"
  last_verified: "2026-12"
---

# Reproducible ML Model Benchmark (`ml-model-benchmark`)

Follow this protocol whenever comparing machine learning models so winners reflect real generalization rather than lucky seeds, leaky preprocessing, or multiple-comparison noise.

## When to Use

- Selecting among candidate model families (e.g., Logistic Regression / Ridge vs Random Forest vs LightGBM / XGBoost / CatBoost vs MLP).
- Verifying whether feature engineering or hyperparameter tuning truly improved over a simple baseline.
- **Do not use** for pure exploratory data profiling (use `ml-eda-checklist` first).

## Benchmarking Rules

### 1. Establish a Non-Negotiable Baseline First
Always benchmark **both**:
1. A **trivial dummy baseline** (`DummyClassifier(strategy="most_frequent")` or `DummyRegressor(strategy="median")`).
2. A **fast linear/interpretable baseline** (Regularized Logistic Regression / Ridge / single shallow Decision Tree) inside an explicit `Pipeline`.

Never declare a complex gradient-boosted or neural model "good" without showing its paired gain over the linear baseline.

### 2. Freeze Identical Folds & Preprocessing Isolation
- Choose the splitter that matches the data structure and respect each class's valid parameters:
  - **IID / stratified classification**: `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`.
  - **Grouped entities**: `GroupKFold(n_splits=5)` — in scikit-learn >= 1.6 you may pass `shuffle=True, random_state=42`; in older versions `GroupKFold` does not accept `random_state` (use deterministic group ordering or `StratifiedGroupKFold(shuffle=True, random_state=42)`).
  - **Time-ordered data**: `TimeSeriesSplit(n_splits=5, gap=...)` — **never** pass `random_state` (`TimeSeriesSplit` is deterministic and raises `TypeError` on `random_state`); set `gap` to buffer overlapping label horizons.
- Wrap all imputers, encoders, scalers, and feature selectors inside `sklearn.pipeline.Pipeline` / `ColumnTransformer` fit strictly on each training fold.
- **Nested CV**: If you tune hyperparameters, run tuning in an **inner CV loop** and evaluate on the **outer CV loop** (or keep tuning strictly out of the final locked test split) to prevent optimistic selection bias.

### 3. Pick Primary + Secondary Metrics & State Optimization Direction
- **Imbalanced classification**: report `PR-AUC` (`average_precision`, **higher is better**), `ROC-AUC` (**higher is better**), `Brier score` / `LogLoss` (**lower is better**), and thresholded `F1` (**higher is better**) instead of raw accuracy.
- **Regression**: report `MAE` and `RMSE` (**lower is better**), alongside `R^2` (**higher is better**) only when variance is meaningful.
- **Operational metrics**: record **fit time (s)**, **inference latency per 1k rows**, and **artifact size**.

### 4. Paired Fold Comparison & Uncertainty (No Arbitrary Std Thresholds)
- Compute **paired per-fold differences** $\Delta_i = \text{score}_{A,i} - \text{score}_{B,i}$ on identical folds and report both `mean(Δ)` and `std(Δ)` (raw fold std alone hides shared fold difficulty).
- To judge whether an observed gain is distinguishable from noise, apply a **Nadeau–Bengio corrected resampled t-test** (accounting for fold overlap) or a **paired bootstrap confidence interval** over folds/predictions.
- **Seed variance**: For stochastic models (XGBoost/LightGBM/MLP/RF), also run multiple random seeds (`seeds=[42, 43, 44]`) on fixed folds and report seed std separately from fold std.
- **Multiple-comparison warning**: Comparing many tuned models against one test set inflates false positives ("winner's curse"); re-verify the top finalist on a fresh locked split or outer fold.

## Benchmark Output Format

Return a markdown comparison table ordered from simplest baseline to most complex candidate:

| Model | Primary Metric (mean ± fold std) | Paired Δ vs Linear Baseline (mean ± std) | Seed Std | Fit Time (s) | Direction |
|---|---|---|---|---|---|
| Dummy Baseline | ... | ... | - | ... | higher/lower better |
| Linear / Ridge Baseline | ... | 0.000 ± 0.000 | ... | ... | ... |
| Candidate Model | ... | ... | ... | ... | ... |

Follow the table with:
- **Statistical & Practical Verdict**: paired difference confidence (Nadeau–Bengio / bootstrap CI) plus latency/complexity tradeoff.
- **Error Slice & Calibration Check**: worst-performing subgroup or calibration gap to inspect next.

## Example Test Prompts

- **Should trigger 1**: `"Compare Logistic Regression, Random Forest, and LightGBM on this imbalanced churn dataset with proper CV and paired fold stats."`
- **Should trigger 2**: `"Set up a nested cross-validation benchmark for our time-series demand regression models without leakage."`
- **Should NOT trigger**: `"Plot a bar chart of monthly revenue by country from this CSV."`
