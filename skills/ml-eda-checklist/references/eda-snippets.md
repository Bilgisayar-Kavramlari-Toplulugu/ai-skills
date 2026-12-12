# Quick Pandas EDA Snippets (Reference Only)

Use these snippets inline during interactive exploratory sessions (not shipped as executable `scripts/`):

```python
# 1. Grain, duplicates, and shape
print(df.shape, "exact_dups=", df.duplicated().sum(), "key_dups=", df[entity_col].duplicated().sum())

# 2. Dtypes and null counts
audit = df.dtypes.to_frame("dtype").assign(
    null_pct=(df.isna().mean() * 100).round(2),
    nunique=df.nunique(dropna=True),
)

# 3. Common sentinel values inside numeric/object columns
sentinels = {-1, -999, 999, 9999, "N/A", "unknown", "NULL", ""}
sentinel_hits = {c: int(df[c].isin(sentinels).sum()) for c in df.columns if df[c].isin(sentinels).any()}

# 4. Near-constant columns (>99.5% single dominant value)
near_const = [c for c in df.columns if df[c].value_counts(normalize=True, dropna=False).iloc[0] > 0.995]
```
