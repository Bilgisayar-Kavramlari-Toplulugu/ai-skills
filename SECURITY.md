# Güvenlik Politikası (`SECURITY.md`)

AI ajan becerileri (`SKILL.md` ve `scripts/`) doğrudan kodlama ajanlarının bağlamına ve yerel araç çalıştırma akışlarına girdiği için, bu depo bir **prompt ve kod tedarik zinciri** olarak yönetilir.

## 5 Katmanlı Savunma Yaklaşımımız

1. **İzin Listesi (Allowlist) Kapsam Koruması**: Dış PR'lar yalnızca tek bir beceriye ait `skills/<ad>/`, `tests/<ad>/` ve `evals/<ad>/` yollarına dokunabilir; bunun dışındaki tüm çekirdek/test/manifest dosyaları `maintainer-core` yetkisi gerektirir.
2. **`main` Dalı Koruması**: Doğrudan push kapalıdır; onay sonrası yeni commit gelirse önceki onaylar otomatik düşer (*Dismiss stale approvals*).
3. **Statik Güvenlik Testleri (`tests/_meta/test_security.py`)**:
   - Unicode kategori tabanlı görünmez karakter ve Tag bloğu (*ASCII smuggling*) / BiDi / variation selector taraması,
   - Gizli HTML yorum içi yönlendirmeler,
   - Türkçe ve İngilizce *prompt injection*, sistem promptu sızdırma ve veri dışarı gönderme kalıpları,
   - Hardcoded API anahtarı / gizli anahtar kalıpları,
   - Yalnızca Python betiklerine izin veren (`skills/*/scripts/` içinde `.sh`/`.js`/`.ts` ve beceriler içinde ikili dosya `.png`/`.pdf` yasak) alias-takipçili Python AST taraması.
4. **Otomatik Tarayıcı (`cisco-ai-skill-scanner`)**: PR'larda ve `main` dalında beceri güvenlik taraması yapılır ve sonuçlar GitHub Code Scanning'e (SARIF) aktarılır.
5. **İzole Fork Testi**: Dış katkıcıların `scripts/` içindeki Python kodları PR açıldığında otomatik çalıştırılmaz; yalnızca bakımcı onay/etiket verdikten sonra izole iş akışında çalıştırılır.

> **Önemli Sınır (Dürüst Konumlandırma):** Statik regex ve AST testleri kasıtlı saldırgana karşı tek başına garanti vermez — yalnızca belirgin saldırıları eleyen bir **hız tümseğidir**. Asıl güvenlik kontrolü insan incelemesi ve `cisco-ai-skill-scanner` analizidir.

## Güvenlik Açığı veya Şüpheli Beceri Bildirimi

Mevcut bir beceride gizli yönlendirme, veri sızdırma girişimi veya güvensiz betik fark ederseniz **herkese açık Issue açmayın**.

- GitHub deposundaki **Security → Advisories → Report a vulnerability** (Private Vulnerability Reporting) butonunu kullanın.
- Kritik durumlarda riskli becerinin `metadata.status` alanı geçici olarak `deprecated` işaretlenir veya acil yama ile kaldırılır.

## Son Kullanıcılar İçin Öneri

Üretim veya hassas ortamlarda değişken `main` dalı yerine doğrulanmış sürüm etiketlerini (`v0.1.0`, `v0.2.0` vb.) sabitleyerek kurulum yapmanız önerilir.
