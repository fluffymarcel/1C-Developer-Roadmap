# Скрипты репозитория

- `validate_repository.py` - проверяет skill frontmatter, совпадение имени навыка и каталога, лимит строк, ссылки на references, структуру JSON evals, Markdown-ссылки и локальные ссылки по документам.
- `install_skills.py` - копирует один или все навыки в Codex или Claude Code. По умолчанию не перезаписывает существующую папку; `--force` создает резервную копию существующего skill directory.

Скрипты используют только стандартную библиотеку Python. Ни один скрипт не запускает 1С, не изменяет ИБ и не вызывает внешнюю сеть.


## Smoke tests

```powershell
python scripts/test_repository.py
```

Tests validate structure, skill/eval correspondence, Codex and Claude installation paths, idempotent re-run, force replacement with backup, user-scope target handling and the 20-topic list. They do not run an LLM, 1C platform, EDT or a real information base.
