---
name: hackathon-24h-mvp-kit
description: 24 saatlik AI hackathonları için acımasız kapsam kesme, saat bazlı çalışma planı, canlı demo/pitch iskeleti ve sık görülen son-dakika felaketlerini önleme kiti. Hackathon proje planlaması veya MVP önceliklendirmesi istendiğinde kullanılır.
license: MIT
compatibility: Works with any AI coding agent; no external binaries required.
metadata:
  category: hackathon-and-community
  language: "tr"
  tags: "hackathon,mvp,pitch,proje-plani,turkce"
  author: "Bilgisayar-Kavramlari-Toplulugu"
  version: "1.0.0"
  maturity: "community"
  status: "active"
  last_verified: "2026-12"
---

# 24 Saatlik AI Hackathon MVP Kiti (`hackathon-24h-mvp-kit`)

Hackathonlarda takımların %80'i teknik yetersizlikten değil, ilk 6 saatte aşırı büyük kapsam seçip son 2 saatte çalışan demoyu yetiştiremediği için elenir. Bu beceri 24 saati **çalışan + anlatılabilir** bir MVP'ye kilitler.

## Ne Zaman Kullanılır

- 24–48 saatlik bir AI/yazılım hackathonunda fikir seçerken, görev dağıtırken veya kapsam keserken.
- Hackathon sunumu / 3 dakikalık jüri pitch iskeleti ve yedek demo planı hazırlarken.
- **Tetiklenmemelidir**: Uzun vadeli kurumsal sistem mimarisi veya birim test/EDA odaklı görevlerde.

## Adım Adım İş Akışı

### 1. Acımasız Kapsam Kesme (1 Çekirdek Döngü Kuralı)
- Ürünü **tek bir uçtan uca kullanıcı akışına** indirge: `Girdi → AI/Model Kararı → Jüriye Görünen Somut Çıktı`.
- **Kesinlikle İlk Sürümde Yapma (Kapsam Dışı Listesi)**:
  - Sıfırdan login/kayıt/OAuth, rol yönetimi, admin paneli veya ödeme sistemi,
  - Özel model ince ayarı (*fine-tuning*) yerine hazır API/ağırlık + sağlam *prompt/RAG* katmanı,
  - Mikroservis mimarisi; tek monolitik FastAPI/Streamlit/Next.js projesi seç.
- Her özellik önerisine tek soru sor: **"Jürinin 3 dakikalık demosunda bu özellik ekranda net fark yaratıyor mu?"** Cevap hayırsa sil.

### 2. Saat Bazlı 24 Saatlik Uygulama Planı
- **0–2. Saat (Kilit & İskelet)**: Problem cümlesini ve tek demo senaryosunu kilitle; repo, `.env.example` ve boş uçtan uca yürüyen iskeleti (*hello-world pipeline*) ayağa kaldır.
- **2–8. Saat (Çekirdek AI Motoru)**: Model/ajan/RAG akışını gerçek 3–5 örnek girdiyle çalıştır; çıktıları JSON/şemayla sabitle.
- **8–14. Saat (Arayüz & Entegrasyon)**: Basit ama temiz arayüzü (Streamlit/Gradio/React) gerçek çekirdek motora bağla; **14. saatte ilk çalışan uçtan uca versiyonu commit'le**.
- **14–18. Saat (Dayanıklılık & Önceden Hazır Örnekler)**: Tek tıkla yüklenen 3 hazır örnek senaryo ekle; API gecikmesine karşı yükleniyor göstergesi ve önbellekli yedek (*fallback*) yanıt koy.
- **18–21. Saat (Özellik Dondurma — Feature Freeze)**: Yeni özellik eklemeyi tamamen durdur; yalnızca demo akışını kıran hataları düzelt.
- **21–24. Saat (Video Yedek & Pitch Provası)**: Canlı demo bozulursa oynatılacak 60 saniyelik ekran kaydı al, 3 dakikalık sunumu zaman tutarak en az 2 kez prova et.

### 3. Jüri Odaklı 3 Dakikalık Pitch İskeleti
1. **0:00–0:30 — Somut Problem (Kanca)**: Gerçek bir sayı veya acı nokta ile başla; soyut genel ifadelerden kaçın.
2. **0:30–1:45 — Canlı Demo (Ürünün Kalbi)**: Slayt değil çalışan arayüzü göster; tek bir temiz senaryoyu baştan sona yürüt.
3. **1:45–2:30 — Teknik Fark & Mimari**: Neden çalıştığını, hangi veri/değerlendirme ölçütüyle doğruladığınızı 1 diyagramla özetle.
4. **2:30–3:00 — Etki, Kısıtlar & Sonraki Adım**: Bilinen kısıtı dürüstçe söyle (jüride güven yaratır) ve gerçek kullanım senaryosuyla bitir.

### 4. Sık Görülen Hackathon Felaketleri (Önlem Listesi)
- Canlı sunumda internet/API kota çökmesi → Önbellekli demo modu + video kaydı zorunlu.
- Son dakika `main` merge çatışması → 18. saatten sonra sadece tek kişi `demo` dalını yönetir.
- Çalışmayan `README` → Tek komutluk çalıştırma notunu ve `.env.example` dosyasını 2. saatte yaz.

## Çıktı Formatı

1. **Tek Cümlelik MVP Tanımı & Kesilen 3 Özellik**
2. **Saatlik Görev Tablosu** (`Zaman Aralığı | Hedef | Teslim Çıktısı | Sorumlu`)
3. **3 Dakikalık Pitch Taslağı** (4 zaman bloğu)
4. **Son 6 Saat Felaket Önleme Kontrol Listesi**

## Örnek Test İstemleri

- **Tetiklenmeli 1**: `"24 saatlik bir yapay zeka hackathonunda RAG tabanlı hukuk asistanı yapacağız; kapsam kesme ve saatlik plan çıkar."`
- **Tetiklenmeli 2**: `"Hackathon projemiz için 3 dakikalık jüri pitch iskeleti ve canlı demo yedek planı hazırla."`
- **Tetiklenmemeli**: `"Tablosal veri setimizdeki sınıf dengesizliği için cross-validation metriği seç."`
