---
name: paper-summarizer-tr
description: Akademik makaleleri (arXiv, PDF, metin) metodoloji, veri seti, deney düzeneği, kısıtlar ve yeniden üretilebilirlik odaklı yapılandırılmış Türkçe özete dönüştürür. Makale özeti, literatür notu veya araştırma değerlendirmesi istendiğinde kullanılır.
license: MIT
compatibility: Works with any AI coding agent; no external binaries required.
metadata:
  category: research-and-academic
  language: "tr"
  tags: "akademik,makale-ozeti,literatur,turkce"
  author: "bkt-ai-community"
  version: "1.0.0"
  maturity: "verified"
  status: "active"
  last_verified: "2026-12"
---

# Yapılandırılmış Türkçe Makale Özeti (`paper-summarizer-tr`)

Akademik makaleleri yüzeysel bir paragrafla özetlemek yerine; problem tanımını, yöntem mimarisini, deneysel kanıtları, kısıtları ve uygulanabilirlik risklerini net biçimde ayıran teknik bir araştırma notu üretir.

## Ne Zaman Kullanılır

- Kullanıcı bir arXiv linki, PDF makale, bildiri metni veya teknik rapor paylaşıp **"bunu özetle / analiz et / not çıkar"** dediğinde.
- Literatür taramasında birden fazla makaleyi aynı formatta kıyaslamak istediğinde.
- **Tetiklenmemelidir**: Doğrudan kod hatası ayıklama, blog/pazarlama metni yazma veya makale dışı genel soru-cevaplarda.

## Analiz Kuralları

1. **Kanıt ve İddiayı Ayır**: Yazarların iddia ettiği katkı ile tablo/deney sonuçlarının gerçekten kanıtladığı bulguyu ayrı tut.
2. **Sayısal Gerçeklik**: Metrikleri tek başına verme; mutlaka hangi veri seti, hangi metrik ve hangi baseline'a kıyasla elde edildiğini yaz. Makalede belirtilmeyen sayıları **asla tahmin etme** — `"Makalede belirtilmemiş"` olarak işaretle.
3. **Teknik Terim Dengesi**: Yerleşik İngilizce kavramları (ör. *self-attention*, *zero-shot*, *ablation study*, *perplexity*) ilk geçtiği yerde parantez içinde koruyarak Türkçe akıcılığı bozmadan teknik doğruluğu sağla.
4. **Tekrarlanabilirlik Taraması**: Kod/veri paylaşımı, hiperparametre detayları, hesaplama maliyeti (GPU/saat) ve tohum (seed) bilgisinin verilip verilmediğini mutlaka kontrol et.

## Zorunlu Türkçe Çıktı Şablonu

```markdown
## 1. Künye ve Tek Cümlelik Öz
- **Başlık / Yazarlar / Yıl / Mekan**: ...
- **Çekirdek Katkı (1–2 cümle)**: ...

## 2. Çözdüğü Problem ve Önceki Yaklaşımların Eksiği
- Hangi darboğaz hedefleniyor ve önceki yöntemler nerede yetersiz kalıyor?

## 3. Önerilen Yöntem / Mimari
- Adım adım çalışma mantığı, kayıp fonksiyonu veya temel tasarım kararı.

## 4. Deney Düzeneği, Veri Setleri ve Temel Bulgular
- **Veri Setleri & Baseline'lar**: ...
- **Ana Sonuçlar**: (Tablo/metrik karşılaştırması; yalnızca makalede geçen sayılar)
- **Ablation (Bileşen Çıkarma) Çıkarımları**: Performansı asıl artıran parça hangisi?

## 5. Kısıtlar, Riskler ve Tekrarlanabilirlik
- **Yazarların Belirttiği / Gözlemlenen Kısıtlar**: ...
- **Kod & Veri Durumu**: Açık / Kısmi / Kapalı
- **Pratikte Kullanım Notu**: Hangi senaryoda doğrudan denenebilir, nerede dikkatli olunmalı?
```

## Teslim Öncesi Kontrol

- Makalede olmayan bir veri seti, hiperparametre veya sonuç uydurulmadığını doğrula.
- Kısa bir **3 maddelik "Ne Zaman Okumalı / Ne Zaman Uygulamalı?"** kararıyla notu bitir.
