# Issue Draft: `class-imbalance-playbook`

- **Önerilen Beceri Adı:** `class-imbalance-playbook`
- **Kategori (`metadata.category`):** `machine-learning`
- **Dil (`metadata.language`):** `en`

## Çözdüğü Problem ve İş Akışı
Dengesiz sınıflandırma problemlerinde (`<5%` azınlık sınıfı) yanlış `accuracy` tuzağını önleyen; `PR-AUC` / kalibrasyon seçimi, `class_weight` ağırlıklandırma, karar eşiği optimizasyonu ve yalnızca CV fold'u içinde örnekleme (SMOTE/undersampling) kurallarını sunan karar ağacı.

## Örnek Test İstemleri
- **Tetiklenmeli 1**: `"My fraud detection dataset has 0.4% positives; design an imbalance-safe training and threshold tuning plan."`
- **Tetiklenmeli 2**: `"Should I use SMOTE or class_weight with LightGBM on a 98:2 binary target?"`
- **Tetiklenmemeli**: `"Summarize this transformer architecture paper in Turkish."`
