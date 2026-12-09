# Публикация и обслуживание репозитория

Репозиторий: <https://github.com/fluffymarcel/1C-Developer-Roadmap>  
Основная ветка: `main`.

## Локальная работа

```powershell
git clone https://github.com/fluffymarcel/1C-Developer-Roadmap.git D:\work\1C-Developer-Roadmap
```

После распаковки или изменения файлов:

```powershell
python scripts/validate_repository.py
```

```powershell
python scripts/test_repository.py
```

```powershell
git diff --check
```

```powershell
git status --short
```

Создавай тематические коммиты. Не используй `git push --force` для публикации обычных изменений.

## GitHub Actions

Workflow `Validate repository` проверяет структуру материалов, формат Agent Skills и связанные инварианты репозитория. Он не компилирует конфигурации 1С, не запускает EDT/Конфигуратор и не заменяет тестирование на целевой версии платформы.

## GitHub About

Текст Description и список из 20 Topics находятся в `GITHUB-ABOUT.md` и `GITHUB-TOPICS.txt`. Topics настраиваются в **Settings → General → Topics** и не являются Git tags.

## Перед публичным релизом

- Выбрать лицензию отдельно для кода, документации и графических материалов.
- Проверить технические утверждения, зависящие от версии платформы, на указанной версии; только после этого менять статус материала на `verified`.
- Прогнать навыки на реальных задачах своей конфигурации и сравнить результат with-skill / baseline.
- Проверить ссылки, версии инструментов и совместимость установщика с актуальными Codex и Claude Code.
- Указать в отчёте среду, версии, выполненные проверки и ограничения.
