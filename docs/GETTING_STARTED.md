# 5 Dakikada Kur ve Dene (`GETTING_STARTED.md`)

Bu rehber, `bkt-ai-skills` becerilerini kendi kodlama ajanınıza kurup ilk kez doğrulamanız için gereken adımları özetler.

---

## 1. Tek Komutla Kurulum

```bash
# Tüm becerileri listele
npx skills add Bilgisayar-Kavramlari-Toplulugu/ai-skills --list

# Bir beceriyi kur (ör. ml-eda-checklist)
npx skills add Bilgisayar-Kavramlari-Toplulugu/ai-skills --skill ml-eda-checklist
```

Claude Code kullanıyorsanız:

```text
/plugin marketplace add Bilgisayar-Kavramlari-Toplulugu/ai-skills
```

## 2. Ajan Üzerinde Test Etme

Kurulumdan sonra proje klasörünüzde ajanınıza beceriyi tetikleyen somut bir istem verin:

```text
Elimdeki customers.csv ile model kurmadan önce EDA ve veri sızıntısı kontrolü yap.
```

Doğrulamak için:
- Ajanın genel tahminler yerine önce **bölme sınırını (split boundary)** sormasını,
- Veri tiplerini ve sentinel değerleri (`-1`, `999`, `"N/A"`) listelemesini,
- [Sızıntı Kırmızı Bayrakları](../skills/ml-eda-checklist/references/leakage-red-flags.md) ölçütlerine atıf yapmasını bekleyin.

## 3. Üretim Ortamı İçin Öneri

Projelerde sabit davranış için `main` yerine etiketlenmiş bir sürüm kullanın (`--branch v0.2.0`) ve ayrıntılar için [Beceri Nedir?](./WHAT_IS_A_SKILL.md) ile [Olgunluk Seviyeleri](./MATURITY_LEVELS.md) belgelerine bakın.
