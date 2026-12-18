# Faz 3 — GitHub Lansman ve Yönetişim Kontrol Listesi

Bu belge, `bkt-ai-skills` deposunun GitHub üzerinde **Public** ortamda güvenli ve denetlenebilir biçimde işletilmesi için gereken ayarları özetler. (Denetlenebilir dışa aktarım örneği: [`.github/rulesets/protect-main.json`](../.github/rulesets/protect-main.json) — otomatik uygulanmaz, GitHub UI/API üzerinden ayarlanır.)

> [!IMPORTANT]
> **GitHub Free Kuralı:** Repository Rulesets ve `CODEOWNERS` yalnızca **Public** depolarda çalışır.

---

## 1. Vitrin Metadata'sı (About, Topics, Social Preview)

- **About Açıklaması**: `Curated, tested and security-scanned Agent Skills (SKILL.md) for AI coding agents. Türkçe/English.`
- **Topics**: `agent-skills`, `ai-agents`, `claude-code`, `cursor`, `codex-cli`, `gemini-cli`, `skill-md`, `llm`, `prompt-engineering`, `machine-learning`, `turkish`
- **Social Preview**: `Settings → General → Social preview` altına `1280x640` boyutunda marka görseli yükleyin.

---

## 2. `main` Dalı Ruleset Ayarları (`protect-main`)

**Settings → Rules → Rulesets → `protect-main`**:

- **Target**: Default branch (`main`)
- **Bypass list**:
  - İkinci bir çekirdek bakımcı eklenene kadar tek yöneticinin kendi PR'larını ve Bot PR'larını merge edebilmesi için yalnızca **`Organization Admin` (Bypass mode: `Pull requests only`)** açık tutulabilir (doğrudan `git push` yine engellidir). İkinci bakımcı atandığında bypass listesi tamamen boşaltılmalıdır.
- **Branch protections**:
  - [x] Restrict deletions & Block force pushes
  - [x] Require a pull request before merging (`1` approval, **Dismiss stale approvals**, **Require review from Code Owners**, **Require conversation resolution**, **Squash** only)
  - [x] **Require status checks to pass** — **Job `name:` değerlerini seçin** (job ID değil!):
    - `Core Path & Scope Guard`
    - `Meta, Spec, Quality & Security Tests`
    - `Skill Security Scanner`

---

## 3. GitHub Actions, `CATALOG_BOT_TOKEN` ve Fork Güvenliği

1. **Workflow Permissions**: `Read repository contents and packages permissions` + `Allow GitHub Actions to create and approve pull requests`.
2. **`CATALOG_BOT_TOKEN` Secret Kurulumu (`update-catalog.yml` için)**:
   - Varsayılan `GITHUB_TOKEN` ile açılan PR'lar diğer workflow'ları (`Validate PR & Main`) tetiklemediği için zorunlu status check'ler beklemede kalabilir.
   - Bu yüzden `Settings → Secrets and variables → Actions → New repository secret` altında `CATALOG_BOT_TOKEN` (yalnızca bu repo için `Contents: Read & write` + `Pull requests: Read & write` yetkili Fine-grained PAT veya GitHub App token'ı) tanımlayın.
3. **Fork PR Politikası**: `Require approval for first-time contributors` (`validate-pr.yml` yalnızca statik analiz yapar; `run-skill-scripts.yml` yalnızca bakımcı `run-skill-tests` etiketi koyduğunda çalışır).

---

## 4. Etiketler (Labels) ve Güvenlik

- **Code security**: `Private vulnerability reporting`, `Secret scanning`, `Push protection`, `Dependabot alerts & security updates` etkin olmalıdır.
- **Yönetişim Etiketleri**: `skill-proposal`, `approved-for-pr`, `good-first-skill`, `run-skill-tests`, `maintainer-core`, `multi-skill-ok`, `automated`, `catalog-sync`, `out-of-scope`, `duplicate`.
- **Sürümler**: Her GitHub Release notu [`CHANGELOG.md`](../CHANGELOG.md) ile eşleşmelidir.
- **Sürüm Etiketleme (merge sonrası)**:

```bash
git checkout main
git pull origin main
git tag v0.2.0 && git push origin v0.2.0
```

---

## 5. Çalıştırılabilir Lansman Komutları (Elle Çalıştırılır)

> **Not:** Aşağıdaki komutlar uzak GitHub deposunu değiştirir; yalnızca yetkili bakımcı tarafından lansman sırasında yerelde çalıştırılmalıdır.

### 5.1 Etiket Oluşturma (`gh label create`)

```bash
REPO="Bilgisayar-Kavramlari-Toplulugu/ai-skills"

gh label create maintainer-core  --repo "$REPO" --color "b60205" --description "Cekirdek script, workflow ve meta-test degisiklik yetkisi" --force
gh label create multi-skill-ok   --repo "$REPO" --color "5319e7" --description "Tek PR icinde birden fazla beceri degisikligine izin ver" --force
gh label create approved-for-pr  --repo "$REPO" --color "0e8a16" --description "Kapsami onaylandi, PR acilabilir" --force
gh label create good-first-skill --repo "$REPO" --color "7057ff" --description "Yeni katilimcilar icin uygun beceri gorevi" --force
gh label create skill-proposal   --repo "$REPO" --color "1d76db" --description "Yeni beceri onerisi" --force
gh label create automated        --repo "$REPO" --color "006b75" --description "Otomasyon botu tarafindan acildi" --force
gh label create catalog-sync     --repo "$REPO" --color "0052cc" --description "Katalog, README ve marketplace senkronizasyon PR'i" --force
gh label create run-skill-tests  --repo "$REPO" --color "fbca04" --description "Bakimci onayi ile beceri scripts birim testlerini calistir" --force
gh label create out-of-scope     --repo "$REPO" --color "cfd3d7" --description "Depo kapsami disinda" --force
gh label create duplicate        --repo "$REPO" --color "cccccc" --description "Mevcut beceri veya Issue ile cakisiyor" --force
```

### 5.2 Yol Haritası Issue Taslaklarını Açma (`docs/roadmap-issues/*.md`)

```bash
REPO="Bilgisayar-Kavramlari-Toplulugu/ai-skills"

for f in docs/roadmap-issues/*.md; do
  title=$(grep -m1 '^# ' "$f" | sed 's/^# //')
  gh issue create \
    --repo "$REPO" \
    --title "$title" \
    --body-file "$f" \
    --label "good-first-skill" \
    --label "skill-proposal"
done
```

### 5.3 `CATALOG_BOT_TOKEN` Secret Kurulumu ve `OrganizationAdmin` Bypass Kaldırma Notu

```bash
# Yalnizca bkt-ai-skills deposu icin Contents (Read & write) + Pull requests (Read & write)
# yetkili Fine-grained PAT veya GitHub App token'ini secret olarak tanimlayin:
gh secret set CATALOG_BOT_TOKEN --repo Bilgisayar-Kavramlari-Toplulugu/ai-skills
```

- **Bypass Politikası Hatırlatması:** İlk kurulumda tek bakımcı kendi PR'larını ve Bot PR'larını merge edebilsin diye `protect-main` ruleset'inde `OrganizationAdmin` (`Pull requests only`) bypass'ı geçici olarak tutulur. **İkinci çekirdek bakımcı atandığında** `Settings → Rules → Rulesets → protect-main` üzerinden `OrganizationAdmin` bypass'ı tamamen kaldırılmalıdır (`.github/rulesets/protect-main.json` referansı ile uyumlu).
