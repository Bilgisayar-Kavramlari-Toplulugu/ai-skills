# Data Leakage & Target Proxy Red Flags

Check every suspiciously predictive feature against these five leakage patterns and run the corresponding quick detection check:

1. **Post-Outcome Timestamps / Statuses**: Columns populated *after* the target event (e.g., `resolved_at`, `refund_amount`, `discharge_status`).
   - *Detection*: `df.assign(_miss=df[col].isna()).groupby(target)["_miss"].mean()` (missingness differs sharply by target class) or check if `col_ts > prediction_ts`.
2. **Monotonic IDs Encoding Time or Batch**: Auto-incrementing `record_id` or batch numbers correlating with label drift.
   - *Detection*: `df[id_col].corr(df[target], method="spearman")` — flag `|rho| > 0.3` on arbitrary identifiers.
3. **Single-Feature Dominance / Unrealistic Signal**: One feature or near-target proxy yields near-perfect separation alone.
   - *Detection*: `roc_auc_score(y, df[col].fillna(0))` — any single raw feature scoring `> 0.95` needs immediate domain sign-off.
4. **Train/Validation Near-Duplicate or Entity Overlap**: Repeated users/devices or near-identical rows leaking across splits.
   - *Detection*: `len(set(train[entity_col]) & set(val[entity_col]))` (must equal `0`) and `pd.util.hash_pandas_object(X_train, index=False)`.
5. **Derived Aggregates Containing Future Windows**: Rolling averages, lifetime totals, or `max_score` computed across full history rather than `<= prediction_time`.
   - *Detection*: Recompute a sample of 20 rows strictly from events `<= prediction_time` and assert `np.allclose(...)`.
