# Agent Skills для 1С

Общая библиотека **15 узких Agent Skills** для Codex, Claude Code и совместимых сред. Один канонический `SKILL.md` на навык; отдельные копии для runtime не поддерживаются.

## Почему единый набор

`SKILL.md` использует общий формат Agent Skills. Основной workflow не зависит от модели, поэтому хранится один раз. Runtime-specific конфигурация - в инсталляторе, plugin manifests или `agents/openai.yaml`, если она действительно нужна. Два почти одинаковых SKILL.md приводят к дрейфу и удваивают работу при исправлениях.

## Каталог

| Навык | Когда вызывать | Основная ценность |
|---|---|---|
| [socratic-tutor](socratic-tutor/SKILL.md) | Явная просьба обучать/проверять | Диагностика, skill map 0–5, spaced review, mastery |
| [1c-project-discovery](1c-project-discovery/SKILL.md) | Перед работой с незнакомым проектом | Карта среды/зависимостей и безопасный scope |
| [1c-bsl-engineering](1c-bsl-engineering/SKILL.md) | Создание/изменение BSL | Контекст модуля, контракт, ошибки и тесты |
| [1c-metadata-engineering](1c-metadata-engineering/SKILL.md) | Изменение XML-метаданных | Минимальный структурно валидный diff |
| [1c-query-performance](1c-query-performance/SKILL.md) | Запросы, неверные итоги, медленные формы/отчеты | Кардинальность, baseline и корректность |
| [1c-extension-engineering](1c-extension-engineering/SKILL.md) | CFE и доработка типовой | Изолированный lifecycle и гейты |
| [1c-integration-engineering](1c-integration-engineering/SKILL.md) | HTTP/API/обмены | Контракты, idempotency, retry, reconciliation |
| [1c-code-review](1c-code-review/SKILL.md) | Review diff перед коммитом/релизом | Доказуемые находки и честный verdict |
| [1c-quality-gate](1c-quality-gate/SKILL.md) | Завершение задачи/релиз | Риск-ориентированная матрица проверок |
| [1c-platform-diagnostics](1c-platform-diagnostics/SKILL.md) | Инциденты и производительность | Безопасная диагностика и таймлайн |
| [1c-version-research](1c-version-research/SKILL.md) | Совместимость/новый API/версионный конфликт | Первичные источники и версия |
| [1c-test-engineering](1c-test-engineering/SKILL.md) | Тест-план, автоматизация и воспроизведение дефектов | Слои тестов, инварианты и фикстуры |
| [1c-form-engineering](1c-form-engineering/SKILL.md) | Управляемые формы и UI-сценарии | Связи реквизитов, обработчики, контексты |
| [1c-reporting-dcs](1c-reporting-dcs/SKILL.md) | Отчеты и СКД | Зерно, агрегаты, контрольные итоги |
| [1c-security-access](1c-security-access/SKILL.md) | Права, роли и безопасность | Проверка всех путей доступа и привилегий |

## Установка

Из корня репозитория:

```powershell
python scripts/install_skills.py --agent codex --target . --skill all
python scripts/install_skills.py --agent claude --target . --skill all
```

Для Codex навыки попадут в `.agents/skills/`, для Claude Code - в `.claude/skills/`. Для пользовательской установки укажи `--scope user` и `--target` как домашний каталог. Скрипт не перезаписывает существующие навыки без `--force`.

## Проверка

```powershell
python scripts/validate_repository.py
```

Каждая папка содержит `SKILL.md` и `evals/evals.json`. Evals - это сценарии и утверждения для проверки поведения. Структурная проверка JSON не заменяет прогон в реальном Codex/Claude. В этой поставке тесты структуры/ссылок локально исполняемы; LLM A/B benchmarking еще не выполнялся.

## Установка одного навыка

```powershell
python scripts/install_skills.py --agent codex --target . --skill 1c-bsl-engineering
```

## Что не включено намеренно

- Не подключаются автоматические MCP-серверы без отдельного решения пользователя.
- Нет скриптов, которые автоматически меняют рабочую ИБ.
- Нет автоматического install hooks с широкими разрешениями.
- Навыки не запускают destructive операции без отдельного согласования операции.
