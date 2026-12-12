# Beceri (Skill) Nedir? (`WHAT_IS_A_SKILL.md`)

Bir **Agent Skill** (`SKILL.md`), AI kodlama ajanlarının belirli bir görev türü geldiğinde otomatik yüklediği modüler ve standartlaştırılmış talimat paketidir.

---

## Nasıl Keşfedilir ve Yüklenir?

```mermaid
flowchart LR
    A["Oturum Başlangıcı"] --> B["Yalnızca name + description Yüklenir (Düşük Bağlam Maliyeti)"]
    B -->|İstem Eşleşirse| C["SKILL.md Tam Gövdesi Yüklenir"]
    C -->|Gerektiğinde| D["references/ Dosyaları Okunur"]
    B -->|Eşleşmezse| E["Yüklenmez (Sıfır Ek Token)"]
```

1. **Keşif (Discovery)**: Ajan başlangıçta tüm kurulu `skills/*/SKILL.md` dosyalarının yalnızca `name` ve `description` alanlarını görür.
2. **Bağlam Maliyeti (Context Cost)**: Her becerinin `description` alanı her konuşma turunda bağlam penceresinde yer kaplar; bu yüzden `<= 1024` karakterde net ve ayırt edici olmalıdır.
3. **Kademeli Yükleme (Progressive Disclosure)**: Uzun şablonlar veya referans listeleri `references/` altında tutulur; `SKILL.md` gövdesi `<= 500` satırda kalır.

## Neden Standartlaştırılmıştır?

Bu depo resmi [`agentskills.io`](https://agentskills.io) (`skills-ref`) spesifikasyonunu ve **Mimari A** (`skills/<beceri-adi>/SKILL.md`) düzenini uygular. Böylece aynı beceri Claude Code, Cursor, Codex CLI, Gemini CLI ve Antigravity'de değişiklik gerektirmeden çalışır.

Sonraki adım: [SKILL.md Anatomisi](./SKILL_ANATOMY.md)
