# Issue Draft: `turkish-nlp-preprocessing`

- **Önerilen Beceri Adı:** `turkish-nlp-preprocessing`
- **Kategori (`metadata.category`):** `llm-and-agents`
- **Dil (`metadata.language`):** `tr`

## Çözdüğü Problem ve İş Akışı
Türkçe metin işlemede sık bozulan `İ`/`I` ve `ı`/`i` büyük-küçük harf dönüşümü, şapkalı/aksanlı karakter normalizasyonu, eklemeli (agglutinative) morfoloji kaynaklı kelime kökü/token patlaması, subword tokenizer seçimi ve Türkçe benchmark değerlendirme tuzaklarını yöneten rehber.

## Örnek Test İstemleri
- **Tetiklenmeli 1**: `"Türkçe müşteri yorumlarını normalize ederken İ/ı bozulmasını önleyen ön işleme ve tokenizer seçimi rehberi uygula."`
- **Tetiklenmeli 2**: `"Türkçe RAG veri setimiz için embedding ve metin temizleme hattındaki hataları denetle."`
- **Tetiklenmemeli**: `"Docker Compose dosyasındaki PostgreSQL port çakışmasını çöz."`
