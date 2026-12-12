# Issue Draft: `git-pr-review-checklist`

- **Önerilen Beceri Adı:** `git-pr-review-checklist`
- **Kategori (`metadata.category`):** `software-and-devtools`
- **Dil (`metadata.language`):** `en`

## Çözdüğü Problem ve İş Akışı
Pull Request incelemelerinde yüzeysel stil yorumları yerine kapsam, test yeterliliği, güvenlik riski, geriye dönük uyumluluk ve hata yönetimi boyutlarını önem derecesine (`Critical` / `Major` / `Minor`) göre sıralayan deterministik PR inceleme kontrol listesi.

## Örnek Tetikleme İstemleri
- **Tetiklenmeli 1**: `"Review this pull request diff for security, missing tests, and breaking API changes."`
- **Tetiklenmeli 2**: `"Audit our release branch diff and give a severity-ordered PR review checklist."`
- **Tetiklenmemeli**: `"Write a pandas script to clean missing timestamps."`
