## Özet ve İlişkili Issue

- İlişkili Onaylı Issue (`approved-for-pr`): #<!-- Issue numarasını yazın -->
- Değişiklik Türü:
  - [ ] Yeni beceri (`skills/<skill-name>/`)
  - [ ] Mevcut beceride iyileştirme / hata düzeltmesi

---

## Gerçek Ajan Test Kanıtı (Zorunlu)

1. **Tetiklenmeli İstem 1**: `...`
2. **Tetiklenmeli İstem 2**: `...`
3. **Tetiklenmemeli İstem (Kapsam Dışı)**: `...`
4. **Gözlemlenen Kısa Çıktı / Davranış Özeti**: `...`

---

## Zorunlu Kontrol Listesi

- [ ] Beceri tek seviye `skills/<skill-name>/SKILL.md` yapısında (iç içe kategori klasörü yok).
- [ ] Bu PR en fazla **1 beceri** klasörüne dokunuyor ve çekirdek dosyalara (`.github/`, `scripts/`, `tests/_meta/`, `plugin.json`) dokunmuyor.
- [ ] `catalog/*.md` ve `README.md` dosyalarını elle değiştirmedim (merge sonrası bot günceller).
- [ ] `metadata` altındaki tüm değerler `string` formatında (`tags: "a,b"`, `version: "1.0.0"`).
- [ ] `SKILL.md` 500 satırın altında ve içeride test/`__pycache__` dosyası yok.
- [ ] `scripts/` varsa `tests/<skill-name>/test_*.py` birim testleri eklendi.
- [ ] Gönderilen tüm içerik özgündür (telifli/GPL alıntı değildir) ve MIT lisansı altında paylaşılmaya uygundur.
- [ ] Yerelde `uv run pytest tests/_meta -v` ve `uv run skills-ref validate skills/<skill-name>` çalıştırıldı ve geçti.
