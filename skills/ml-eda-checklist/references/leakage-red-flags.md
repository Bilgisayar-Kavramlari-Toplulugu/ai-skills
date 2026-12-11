# Data Leakage & Target Proxy Red Flags

Check every suspiciously predictive feature against these five common leakage patterns:

1. **Post-Outcome Timestamps**: Columns populated *after* the target event (e.g., `resolved_at`, `refund_amount`, `discharge_status` when predicting readmission at admission time).
2. **Monotonic IDs Encoding Time or Batch**: Auto-incrementing `record_id` or batch numbers that correlate with label drift or collection order.
3. **Global Preprocessing Before Split**: `StandardScaler`, TF-IDF, PCA, SMOTE, or target mean encoding fit on the combined dataset instead of inside each training fold.
4. **Entity Overlap Across Splits**: Multiple transactions, visits, or frames from the same user/device appearing in both train and validation folds.
5. **Derived Aggregates Containing Future Windows**: Rolling averages, lifetime totals, or `max_score` computed across the entire history rather than strictly `<= prediction_time`.
