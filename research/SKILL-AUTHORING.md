# Исследование правил создания Agent Skills

Дата среза: 9 декабря 2026 года. Эта страница фиксирует доступные официальные документы и проверенные разделы, а не утверждает, что существует 15 отдельных датированных публикаций после августа 2026 года у каждой компании. У части официальной документации нет даты публикации/обновления на странице; поэтому датировать ее задним числом нельзя.

## Основной вывод

Стандарт Agent Skills общий: папка навыка, `SKILL.md`, YAML frontmatter с `name` и `description`, необязательные `references/`, `scripts/`, `assets/`. Codex и Claude Code имеют различные способы обнаружения, установки и дополнительные поля. Поэтому **тело навыка должно быть единым**, а runtime-specific адаптация вынесена отдельно.

## Сопоставление

| Тема | OpenAI / Codex | Anthropic / Claude Code | Решение в этом проекте |
|---|---|---|---|
| Общий формат | Agent Skills, `SKILL.md` | Agent Skills, `SKILL.md` | Один источник `skills/<name>/` |
| Обязательные поля | `name`, `description` | `name`, `description` | Использовать только общие поля в базовом frontmatter |
| Путь проекта | `.agents/skills/` | `.claude/skills/` | Инсталлятор копирует одну каноническую папку в соответствующий каталог |
| Доп. UI/agent config | `agents/openai.yaml` / plugin metadata | plugin metadata, hooks, allowed-tools | Разделять адаптеры, не дублировать инструкции |
| Триггер | Короткое, ясное описание what + when | Description/when-to-use, discovery metadata | Конкретные фразы и задачи; отрицательные триггеры в теле |
| Контекст | Progressive disclosure, skill body по активации | Progressive disclosure, ссылки/файлы по необходимости | Короткий SKILL.md; детали только по ссылкам |
| Инструменты | Не предполагаем лишние tools | Claude может задавать allowed-tools | В общей версии не ограничивать tools несуществующим списком |
| Безопасность | Tool permission и approval на high-impact действия | Permission modes / allowed tools | Явно описывать границы и точку остановки |
| Проверка | Evals, with/without-skill comparison | Skill creator, baseline, evals, iterative loop | Evals по конкретным рабочим кейсам; не заявлять эффективность без запуска на моделях |

## Правила, которые приняты

1. **Навык не должен повторять системные инструкции модели.** Он сообщает локальный workflow, доменную модель, ограничения конкретного инструмента или выходной контракт.
2. **Название короткое и устойчивое.** Нижний регистр, латиница, цифры и дефисы; папка и `name` совпадают.
3. **Description отвечает на два вопроса:** что делает и в каких ситуациях должен сработать. Не превращать его в список всех возможных задач.
4. **Негативные триггеры важны.** Например, одноразовое «объясни запрос 1С» не должно активировать полный workflow анализа всей конфигурации.
5. **Progressive disclosure.** `SKILL.md` хранит последовательность, а большие справочники лежат в references и открываются только при необходимости.
6. **Scripts для точности, не для имитации интеллекта.** Повторяемые структурные проверки выполняются программой; интерпретация неоднозначной предметной логики остается за агентом и человеком.
7. **Проверяй baseline.** Evals должны сравнить поведение без навыка и с навыком на одних и тех же задачах. Без baseline нельзя утверждать, что навык «повышает продуктивность».
8. **Не завышай verdict.** Если инструмент отсутствует, индекс неполный или тест не запускался, вывод обязан это сказать.
9. **Безопасность - часть workflow.** Чтение и анализ безопаснее записи; операции с ИБ, обновления, миграции, публикации и удаления требуют отдельной проверки полномочий и среды.
10. **Контекстный бюджет учитывается.** Не читать все references заранее, не грузить огромный каталог при каждом вызове, не создавать по навыку на каждое имя объекта.

## Официальные материалы OpenAI, которые проверялись

- [Create skills for Codex](https://developers.openai.com/codex/skills) - создание и структура Codex Skills.
- [Use skills in Codex](https://developers.openai.com/codex/skills) - обнаружение и использование.
- [Build skills](https://developers.openai.com/plugins/build/skills) - примеры структуры `SKILL.md`.
- [Skills - Plugins concepts](https://developers.openai.com/plugins/concepts/skills) - различие между skill workflow и MCP tool.
- [Plugin architecture](https://developers.openai.com/plugins/concepts/plugins) - пакетирование Skills, MCP и дополнительных ресурсов.
- [Skills in the API](https://developers.openai.com/api/docs/guides/tools-skills) - каталог, upload, versioning, контекст и безопасность.
- [Rethinking skills and prompts for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) - 11 сентября 2026; пересмотр раздутых prompts, Skills и AGENTS.md.
- [OpenAI Plugins repository](https://github.com/openai/plugins) - текущие примеры и наборы плагинов.
- [OpenAI plugin writing-skills example](https://github.com/openai/plugins/tree/main/plugins/superpowers/skills/writing-skills) - test-driven authoring как методология документации.
- [OpenAI API skill example](https://developers.openai.com/cookbook/examples/skills_in_api) - пакет навыка с поддерживающими файлами.
- [Deprecated Codex skills repository](https://github.com/openai/skills) - явно помечен deprecated; не использовать как главный актуальный шаблон.

Эти URL являются отдельными официальными страницами, разделами, примерами или репозиториями, но не все из них имеют дату публикации после августа 2026. Единственная явно датированная актуальная публикация, использованная здесь, - статья от 11 сентября 2026. Я не утверждаю, что нашел 15 независимых post-Aug-2026 страниц OpenAI, поскольку поиском подтверждается меньше отдельных авторитетных материалов.

## Официальные материалы Anthropic, которые проверялись

- [Claude Code Skills](https://code.claude.com/docs/en/skills) - создание, размещение и вызов навыков.
- [Create custom skills](https://docs.anthropic.com/en/docs/claude-code/skills) - официальная документация Claude Code.
- [Anthropic public skills repository](https://github.com/anthropics/skills) - структура и примеры.
- [Skill Creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) - цикл draft → evals → baseline → benchmark → iterate.
- [Skill Creator schemas](https://github.com/anthropics/skills/tree/main/skills/skill-creator/references) - схемы evals и оценки.
- [Official Claude plugins](https://github.com/anthropics/claude-plugins-official) - плагинные примеры.
- [Agent Skills announcement](https://www.anthropic.com/news/skills) - развитие Skills в продуктах Anthropic.
- [Agent Skills open standard](https://agentskills.io/specification) - стандарт формата.

### Прозрачность даты

Anthropic documentation is rolling documentation; many pages do not expose a reliable “published after August 2026” date. I will not invent publication dates or claim 15 unique dated articles. Instead, this repository documents the current official behavior and pins the sources for re-verification.

## Тестирование навыков

Минимум на каждый навык:
- один прямой сценарий, который обязан активировать навык;
- один похожий запрос, который не должен его активировать;
- один сложный/пограничный пример;
- проверяемые assertions для структуры, состава отчета, безопасных операций или наличия доказательств;
- сравнение with-skill и baseline на одинаковом запросе при наличии runtime;
- проверка токенов/времени только если доступны реальные замеры.

В этой поставке `evals/evals.json` содержит разработанные тестовые сценарии и ожидаемые свойства. Они прошли структурную проверку, но не запускались в Codex/Claude как LLM benchmark; поэтому улучшение success rate пока не доказано.

## Почему не раздельные навыки для Codex и Claude

Раздельное содержимое ведет к разным исправлениям, разным трактовкам правил и дрейфу версий. Большинство 1С-workflow не привязано к конкретному провайдеру. Разделять нужно только:
- инструкции установки/обнаружения;
- поля вроде `agents/openai.yaml`;
- plugin manifests / hooks / UI-интеграции;
- специфичные tool adapters, когда они реально существуют.

Один и тот же `SKILL.md` можно устанавливать в оба runtime. Тесты следует запускать отдельно в каждом поддерживаемом агенте - совместимость формата не равна гарантии одинакового поведения модели.


## Дополнительные материалы, проверенные в декабре 2026 года

### OpenAI

- [Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering) - актуальные общие принципы постановки задач; это не отдельный skill-authoring стандарт.
- [Using GPT-6](https://developers.openai.com/api/docs/guides/latest-model) - поведение модели, следование инструкциям и необходимость аудита доступных ей инструкций.
- [Create Skill API](https://developers.openai.com/api/reference/resources/skills/methods/create) - схема API создания skill bundle.
- [Create Skill TypeScript reference](https://developers.openai.com/api/reference/typescript/resources/skills/methods/create) - типизированный интерфейс загрузки.
- [Using tools](https://developers.openai.com/api/docs/guides/tools) - место Skills относительно MCP, function calling, shell и других tools.
- [Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills) - eval-driven проверка; страница старше целевого августа 2026, поэтому используется как методический источник, а не как доказательство новейшей политики.

### Anthropic

- [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) - общая архитектура, автоматическое обнаружение, композиция и условия доступа.
- [Claude Managed Agents skills](https://platform.claude.com/docs/en/managed-agents/skills) - загрузка с GitHub, расположение `.claude/skills`, граница доверия и риск сторонних коммитов.
- [Using Agent Skills with the API](https://platform.claude.com/docs/en/build-with-claude/skills-guide) - версии, типы skills и связь с code execution.
- [Official skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) - baseline/with-skill runs, evals, измерение токенов/времени, итеративное улучшение.
- [Skill-creator eval schema](https://github.com/anthropics/skills/blob/main/skills/skill-creator/references/schemas.md) - схема prompts, inputs и expectations.
- [Official skill-creator source](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) - подробный процесс оценки и анализа variance.
- [Claude plugins skill creator](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/skill-creator) - отдельный дистрибутив навыка создания и анализа skills.
- [Agent Skills donation to AAIF](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation) - опубликовано 22 октября 2026; подтверждает передачу открытого стандарта Agent Skills в Agentic AI Foundation.

**Ограничение исследования:** официальные сайты постоянно обновляют документацию; дата публикации у большинства справочных страниц отсутствует или не является датой содержания. Поэтому нельзя честно заявить о 15 самостоятельных публикациях OpenAI и 15 самостоятельных публикациях Anthropic, каждая из которых опубликована после 1 августа 2026 года. В репозитории перечислены релевантные страницы и явно отмечено, где материал старше целевого периода или без подтвержденной даты. Число страниц не подменяет качество и применимость инструкции.


Полный журнал объема работы, проверок и ограничений: [EXECUTION-REPORT.md](EXECUTION-REPORT.md).
