# Güvenlik Politikası (`SECURITY.md`)

AI ajan becerileri (`SKILL.md` ve `scripts/`) doğrudan kodlama ajanlarının bağlamına ve yerel araç çalıştırma akışlarına girdiği için, bu depo bir **prompt ve kod tedarik zinciri** olarak yönetilir.

## 5 Katmanlı Savunma Yaklaşımımız

1. **Çekirdek Dosya ve Kapsam Koruması**: Dış PR'lar aynı anda hem beceri klasörüne hem de CI/otomasyon/manifest dosyalarına dokunamaz; her PR en fazla bir beceri içerir.
2. **`main` Dalı Koruması**: Doğrudan push kapalıdır; onay sonrası yeni commit gelirse önceki onaylar otomatik düşer (*Dismiss stale approvals*).
3. **Sıfır-Bağımlılıklı Statik Güvenlik Testleri (`tests/_meta/test_security.py`)**:
   - Görünmez Unicode ve çift yönlü metin manipülasyonu (*Trojan Source* / BiDi override),
   - Gizli HTML yorum içi yönlendirmeler,
   - Türkçe ve İngilizce *prompt injection* / veri sızdırma kalıpları,
   - Hardcoded API anahtarı / gizli anahtar kalıpları,
   - `scripts/*.py` için Python AST taraması (`eval`, `exec`, `subprocess(..., shell=True)`, `~/.ssh`, `.aws`, `.env` erişimi) ve tehlikeli shell pipe kalıpları.
4. **Otomatik Tarayıcı (`cisco-ai-skill-scanner`)**: PR'larda ve `main` dalında beceri güvenlik taraması yapılır ve sonuçlar GitHub Code Scanning'e (SARIF) aktarılır.
5. **İzole Fork Testi**: Dış katkıcıların `scripts/` içindeki Python kodları PR açıldığında otomatik çalıştırılmaz; yalnızca bakımcı onay/etiket verdikten sonra izole iş akışında çalıştırılır.

## Güvenlik Açığı veya Şüpheli Beceri Bildirimi

Mevcut bir beceride gizli yönlendirme, veri sızdırma girişimi veya güvensiz betik fark ederseniz **herkese açık Issue açmayın**.

- GitHub deposundaki **Security → Advisories → Report a vulnerability** (Private Vulnerability Reporting) butonunu kullanın.
- Kritik durumlarda riskli becerinin `metadata.status` alanı geçici olarak `deprecated` işaretlenir veya acil yama ile kaldırılır.

## Son Kullanıcılar İçin Öneri

Üretim veya hassas ortamlarda değişken `main` dalı yerine doğrulanmış sürüm etiketlerini (`v0.1.0`, `v0.2.0` vb.) sabitleyerek kurulum yapmanız önerilir.
