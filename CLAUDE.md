@AGENTS.md

# CLAUDE.md

Claude Code oturumlarında yukarıdaki `@AGENTS.md` içe aktarması ile tüm depo kuralları otomatik yüklenir.
Ek olarak:
- Dış katkıcı PR'larında otomatik üretilen `catalog/*.md`, `README.md` katalog bloğu ve `.claude-plugin/marketplace.json` dosyalarına dokunmayın.
- Bakımcı veya çekirdek değişikliklerde her zaman `uv run python scripts/build_catalog.py` ve `uv run pytest tests -v` çalıştırın.
