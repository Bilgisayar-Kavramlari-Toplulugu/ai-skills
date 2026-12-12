# Olgunluk Seviyeleri (`MATURITY_LEVELS.md`)

Her becerinin `metadata.maturity` alanı kullanıcıya o becerinin hangi doğrulama aşamalarından geçtiğini şeffaf biçimde gösterir. Bu kurallar `tests/_meta/test_evals.py` ve `tests/_meta/test_quality.py` ile otomatik denetlenir.

---

## Seviye Ölçütleri

| Seviye | Kim Atar? | Zorunlu Ölçütler |
|---|---|---|
| **`incubator`** | Katkıcı / Bakımcı | Yeni veya `other` kategorisindeki deneysel beceri. CI + güvenlik taraması geçer ve `evals/<ad>/cases.yaml` dosyası bulunur. |
| **`community`** | Katkıcı / Bakımcı | Tüm CI, `skills-ref`, link/hijyen ve güvenlik taramalarından geçmiş, insan incelemesi almış beceri. `evals/<ad>/cases.yaml` içinde **en az 2 `should_trigger: true` + 1 `should_trigger: false`** test vakası zorunludur. |
| **`verified`** | **Yalnızca Bakımcı** | `community` şartlarına ek olarak, bakımcının beceriyi gerçek bir ajan oturumunda uçtan uca denediğine dair `evals/<ad>/cases.yaml` içinde **`verified_observations`** özeti kayıtlıdır ve `metadata.last_verified` tarihi **12 aydan eski değildir**. |

> **Dürüstlük İlkesi:** Bir beceri CI testlerinden geçse bile gerçek ajanda canlı gözlem kaydı (`verified_observations`) eklenene kadar `community` seviyesinde tutulur.
