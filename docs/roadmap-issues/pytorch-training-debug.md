# Issue Draft: `pytorch-training-debug`

- **Önerilen Beceri Adı:** `pytorch-training-debug`
- **Kategori (`metadata.category`):** `machine-learning`
- **Dil (`metadata.language`):** `en`

## Kapsam
`model.train()`/`eval()` unutulması, `zero_grad()` eksikliği, loss fonksiyonu/aktivasyon uyumsuzluğu (`BCEWithLogitsLoss` + `sigmoid` çiftlemesi), NaN gradient teşhisi ve tek batch overfit testi protokolü.
