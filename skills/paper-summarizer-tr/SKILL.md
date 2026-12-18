---
name: paper-summarizer-tr
description: Akademik makaleleri (arXiv, PDF, metin) metodoloji, veri seti, deney düzeneği, kısıtlar ve yeniden üretilebilirlik odaklı yapılandırılmış Türkçe özete dönüştürür. Makale özeti, literatür notu veya araştırma değerlendirmesi istendiğinde kullanılır.
license: MIT
compatibility: Works with any AI coding agent; no external binaries required.
metadata:
  category: research-and-academic
  language: "tr"
  tags: "akademik,makale-ozeti,literatur,turkce"
  author: "Bilgisayar-Kavramlari-Toplulugu"
  version: "1.1.0"
  maturity: "community"
  status: "active"
  last_verified: "2026-12"
---

# Yapılandırılmış Türkçe Makale Özeti (`paper-summarizer-tr`)

Akademik makaleleri yüzeysel bir paragrafla özetlemek yerine; problem tanımını, yöntem mimarisini, deneysel kanıtları, kaynak konumlarını, kısıtları ve uygulanabilirlik risklerini net biçimde ayıran teknik bir araştırma notu üretir.

## Ne Zaman Kullanılır

- Kullanıcı bir arXiv linki, PDF makale, bildiri metni veya teknik rapor paylaşıp **"bunu özetle / analiz et / not çıkar"** dediğinde.
- Literatür taramasında birden fazla makaleyi aynı formatta kıyaslamak istediğinde.
- **Tetiklenmemelidir**: Doğrudan kod hatası ayıklama, blog/pazarlama metni yazma veya makale dışı genel soru-cevaplarda.

## Girdi Yönetimi ve Analiz Kuralları

1. **Girdi Sınırlarını Yönet**:
   - **Okunamayan / taranmış PDF**: Metin katmanı çıkmıyorsa tahmin yürütme; kullanıcıdan OCR uygulanmış metin veya ilgili sayfaların metnini iste.
   - **Çok uzun makale / ek (Appendix)**: Özet, Giriş, Yöntem, Deneyler ve Kısıtlar bölümlerini sıra ile tara; hiperparametre ve ek ablasyonlar için **Appendix** bölümünü mutlaka kontrol et.
   - **Yalnızca grafikte verilen sonuçlar**: Net sayı okunamıyorsa değer uydurma; `"Yalnızca Şekil X'te görsel olarak verilmiş"` diye işaretle.
2. **Kaynak Yeri Zorunluluğu**: Her önemli iddia ve sayısal sonuç için makaledeki yerini parantez içinde belirt (ör. `(Bölüm 3.2, s. 5, Tablo 2)`). Konum tespit edilemiyorsa **`(Yer belirtilemedi)`** yaz.
3. **Kanıt, İddia ve Sayısal Gerçeklik**: Yazarların iddia ettiği katkı ile deneylerin kanıtladığını ayır; metrikleri veri seti ve baseline ile birlikte ver. Makalede olmayan sayıları **asla tahmin etme** (`"Makalede belirtilmemiş"`).
4. **Dil ve Terim Dengesi**: Varsayılan çıktı dili Türkçe'dir (*self-attention*, *zero-shot*, *ablation study* gibi terimler ilk geçtiği yerde parantez içinde korunur). Kullanıcı açıkça **İngilizce özet** isterse aynı 6 bölümlü şablonu İngilizce üret.

## Zorunlu Çıktı Şablonu

```markdown
## 1. Künye ve Tek Cümlelik Öz
- **Başlık / Yazarlar / Yıl / Mekan**: ...
- **Çekirdek Katkı (1–2 cümle)**: ... (Kaynak yeri)

## 2. Çözdüğü Problem ve Önceki Yaklaşımların Eksiği
- Hedeflenen darboğaz ve önceki yöntemlerin sınırları ... (Kaynak yeri)

## 3. Önerilen Yöntem / Mimari
- Adım adım çalışma mantığı, kayıp fonksiyonu veya temel tasarım kararı ... (Kaynak yeri)

## 4. Deney Düzeneği, Veri Setleri ve Temel Bulgular
- **Veri Setleri & Baseline'lar**: ... (Tablo/Bölüm)
- **Ana Sonuçlar**: (Yalnızca makalede geçen sayılar ve kaynak yeri)
- **Ablation & Appendix Çıkarımları**: Performansı asıl artıran parça ve ek bulgular ...

## 5. Kısıtlar, Riskler ve Tekrarlanabilirlik
- **Kısıtlar**: ... (Kaynak yeri)
- **Kod, Veri ve Maliyet Durumu**: Açık / Kısmi / Kapalı · Seed / GPU bilgisi
- **Pratikte Kullanım Notu**: ...

## 6. Ne Zaman Okumalı / Ne Zaman Uygulamalı?
1. ...
2. ...
3. ...
```

### Çoklu Makale Karşılaştırma Tablosu (Birden Fazla Makale Verildiğinde)

| Makale | Problem / Yöntem | Ana Veri Seti & Metrik | Güçlü Yönü | Ana Kısıtı |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

## Örnek Test İstemleri

- **Tetiklenmeli 1**: `"Şu arXiv makalesinin yöntemini, deney sonuçlarını ve kısıtlarını Türkçe olarak özetle."`
- **Tetiklenmeli 2**: `"Elimdeki 3 RAG makalesini aynı şablonla analiz edip tek tabloda karşılaştır."`
- **Tetiklenmemeli**: `"FastAPI uygulamamdaki CORS hatasını düzelt."`
