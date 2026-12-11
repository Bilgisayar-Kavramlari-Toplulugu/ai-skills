# Faz 3 — GitHub Lansman ve Yönetişim Kontrol Listesi

Bu belge, yerel `bkt-ai-skills` deposu doğrulandıktan sonra GitHub'a yüklenip **Public** ortamda güvenli ve kontrol edilebilir biçimde yayına alınması için izlenecek kesin adımları içerir.

> [!IMPORTANT]
> **Kurulum Sırası Kritiktir (GitHub Free Kuralı):**
> GitHub Free hesaplarda (kişisel veya organizasyon) **Repository Rulesets** ve **`CODEOWNERS`** kuralları **Private depolarda çalışmaz**. Bu nedenle önce yerel hazırlığı bitirip repoyu GitHub'a yükleyin, **Public** yaptıktan hemen sonra Ruleset ve güvenlik ayarlarını açın.

---

## 1. Organizasyon ve Placeholder Değişimi

Şablonlarda varsayılan organizasyon adı olarak `bkt-ai-community` kullanılmıştır. Farklı bir GitHub Organization (ör. `bilgisayar-kavramlari`) veya kullanıcı adı açarsanız ilk push öncesi şu dosyalardaki `bkt-ai-community` metnini kendi organizasyon adınızla değiştirin:

- `plugin.json`
- `.claude-plugin/plugin.json`
- `README.md`
- `.github/CODEOWNERS` (ek olarak takım/kullanıcı adını yazın, ör. `* @kadir...` veya `* @org/maintainers`)
- `scripts/build_catalog.py` (varsayılan repo/owner sabitleri)
- `catalog/*.md` ve `.claude-plugin/marketplace.json` (değişiklik sonrası `uv run python scripts/build_catalog.py` çalıştırın)

---

## 2. İlk Push ve Repoyu Public Yapma

```bash
git add .
git commit -m "feat: initialize bkt-ai-skills architecture, meta tests, and verified seed skills"
git remote add origin https://github.com/<ORG>/bkt-ai-skills.git
git push -u origin main
```

Ardından GitHub Web UI üzerinden:
- **Settings → General → Danger Zone → Change repository visibility → Make public**.

---

## 3. `main` Dalı Ruleset Ayarları (Kesin Koruma)

**Settings → Rules → Rulesets → New ruleset → New branch ruleset**:

- **Ruleset Name**: `protect-main`
- **Enforcement status**: `Active`
- **Target branches**: Include default branch (`main`)
- **Bypass list**: **Boş bırakın** (Bot PR modeli kullanıldığı için bakımcı dahil kimse doğrudan `main`'e push atmaz).
- **Branch protections** (aşağıdakileri işaretleyin):
  - [x] **Restrict deletions**
  - [x] **Require a pull request before merging**
    - Required approvals: `1`
    - [x] **Dismiss stale pull request approvals when new commits are pushed** *(onay sonrası zararlı commit eklenmesini engeller)*
    - [x] **Require review from Code Owners**
    - [x] **Require conversation resolution before merging**
    - Allowed merge methods: Yalnızca **Squash** (`Squash and merge`)
  - [x] **Require status checks to pass**
    - [x] Require branches to be up to date before merging *(opsiyonel, çatışmayı azaltır)*
    - Required checks ekleyin: `core-path-guard`, `meta-and-quality`, `skill-security-scan` *(ilk PR/push çalıştıktan sonra listeden seçin)*
  - [x] **Block force pushes**

> **Not (`CODEOWNERS` Yetkisi):** İleride kategori sorumluları eklediğinizde, GitHub `CODEOWNERS` mekanizmasının çalışması için ilgili kullanıcı/takımın en az `Write` yetkisine sahip olması gerekir (`Triage` yetkisi `CODEOWNERS` onayı veremez; Ruleset aktif olduğu için `Write` yetkisi doğrudan `main`'e push hakkı tanımaz).

---

## 4. GitHub Actions ve Fork Güvenliği

**Settings → Actions → General**:

- **Workflow permissions**:
  - [x] **Read repository contents and packages permissions** *(En az yetki! `update-catalog.yml` kendi içinde `contents: write` ve `pull-requests: write` talep eder.)*
  - [x] **Allow GitHub Actions to create and approve pull requests** *(Bot PR açan `update-catalog.yml` iş akışı için **ZORUNLU**)*
- **Fork pull request workflows from outside collaborators**:
  - Önerilen (Dengeli): **Require approval for first-time contributors** (`validate-pr.yml` yalnızca statik analiz yaptığı için ilk katkı dışı PR'lar hızlı geri bildirim alır; `run-skill-scripts.yml` ise yalnızca bakımcı `run-skill-tests` etiketi koyduğunda çalışır).
  - En Sıkı Seçenek: **Require approval for all outside collaborators** (her dış PR'da önce "Approve and run" tıklarsınız).

---

## 5. Güvenlik ve Topluluk Ayarları

1. **Settings → Code security**:
   - [x] **Private vulnerability reporting** → Enable (`SECURITY.md` ile uyumlu).
   - [x] **Code scanning** (SARIF yüklemeleri `main` ve kendi repo PR'larında otomatik görünür).
2. **Labels (Etiketler)** oluşturun:
   - `approved-for-pr` (yeşil — Issue-First onayı)
   - `good-first-skill` (mavi — topluluk başlangıç fikirleri)
   - `run-skill-tests` (mor — `scripts/` içeren PR'larda izole pytest tetikleyicisi)
   - `maintainer-core` (turuncu — çekirdek dosyaları düzenleyen bakımcı PR'ı)
   - `multi-skill-ok` (sarı — birden fazla beceriye dokunan bakımcı PR'ı)
   - `duplicate` / `out-of-scope` (gri/kırmızı)
3. **İlk `good-first-skill` Issue'ları**: Her kategoriden toplam 15–20 net başlangıç önerisi açın (ör. `seaborn-publication-plots`, `pytorch-training-loop`, `rag-eval-ragas`, `fastapi-ml-serving`, `uv-ruff-pytest-starter`).
4. **İlk Sürüm Etiketi (`v0.1.0`)**: İlk katalog senkronizasyonu tamamlandıktan sonra `v0.1.0` tag'i ve GitHub Release yayınlayın.
